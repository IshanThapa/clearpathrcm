"""HTMX endpoints. Each returns an HTML fragment that replaces part of the page."""
from typing import Annotated

from email_validator import EmailNotValidError, validate_email
from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .. import estimator, ratelimit
from ..config import settings
from ..content import SERVICE_CHOICES
from ..database import get_db
from ..models import ContactRequest, Subscriber
from ..templating import render

router = APIRouter(prefix="/htmx", default_response_class=HTMLResponse)

FormStr = Annotated[str, Form()]


def _client_ip(request: Request) -> str:
    return request.client.host if request.client else "unknown"


def _normalize_email(value: str) -> str | None:
    try:
        return validate_email(value, check_deliverability=False).normalized
    except EmailNotValidError:
        return None


@router.post("/contact")
def submit_contact(
    request: Request,
    db: Session = Depends(get_db),
    name: FormStr = "",
    email: FormStr = "",
    phone: FormStr = "",
    organization: FormStr = "",
    specialty: FormStr = "",
    service_interest: FormStr = "",
    message: FormStr = "",
    website: FormStr = "",  # honeypot: hidden from humans, bots fill it in
):
    form = {
        "name": name.strip(),
        "email": email.strip(),
        "phone": phone.strip(),
        "organization": organization.strip(),
        "specialty": specialty.strip(),
        "service_interest": service_interest,
        "message": message.strip(),
    }

    if website:
        return render(request, "partials/contact_success.html", name=form["name"])

    errors = {}
    if not form["name"] or len(form["name"]) > 120:
        errors["name"] = "Please enter your name."
    normalized = _normalize_email(form["email"])
    if not normalized:
        errors["email"] = "Please enter a valid email address."
    if len(form["phone"]) > 40:
        errors["phone"] = "Phone number is too long."
    if len(form["organization"]) > 160:
        errors["organization"] = "Organization name is too long."
    if len(form["specialty"]) > 120:
        errors["specialty"] = "Specialty is too long."
    if form["service_interest"] not in SERVICE_CHOICES:
        errors["service_interest"] = "Please choose a service."
    if not 10 <= len(form["message"]) <= 2000:
        errors["message"] = "Please write between 10 and 2,000 characters."

    if not errors and not ratelimit.allow(f"contact:{_client_ip(request)}", settings.contact_rate_limit):
        errors["form"] = "Too many requests from your network. Please try again later or email us directly."

    if errors:
        return render(request, "partials/contact_form.html", form=form, errors=errors, choices=SERVICE_CHOICES)

    db.add(
        ContactRequest(
            name=form["name"],
            email=normalized,
            phone=form["phone"] or None,
            organization=form["organization"] or None,
            specialty=form["specialty"] or None,
            service_interest=form["service_interest"],
            message=form["message"],
        )
    )
    db.commit()
    return render(request, "partials/contact_success.html", name=form["name"])


@router.post("/subscribe")
def subscribe(request: Request, db: Session = Depends(get_db), email: FormStr = ""):
    normalized = _normalize_email(email.strip())
    if not normalized:
        return render(request, "partials/subscribe_form.html", sub_email=email, sub_error="Enter a valid email.")
    if not ratelimit.allow(f"subscribe:{_client_ip(request)}", 10):
        return render(request, "partials/subscribe_form.html", sub_email=email, sub_error="Too many attempts. Try later.")

    db.add(Subscriber(email=normalized))
    try:
        db.commit()
    except IntegrityError:
        db.rollback()  # already subscribed — respond the same way
    return render(request, "partials/subscribe_success.html")


@router.post("/estimate")
def estimate(
    request: Request,
    monthly_revenue: FormStr = "",
    collection_rate: FormStr = "",
    denial_rate: FormStr = "",
    ar_days: FormStr = "",
):
    result, error = estimator.parse(
        {
            "monthly_revenue": monthly_revenue,
            "collection_rate": collection_rate,
            "denial_rate": denial_rate,
            "ar_days": ar_days,
        }
    )
    return render(request, "partials/estimate_result.html", estimate=result, error=error)
