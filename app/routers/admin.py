import secrets
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..config import settings
from ..content import SERVICE_CHOICES
from ..database import get_db
from ..models import LEAD_STATUSES, ContactRequest, Subscriber
from ..templating import render

security = HTTPBasic(realm="Admin")


def require_admin(credentials: Annotated[HTTPBasicCredentials, Depends(security)]) -> str:
    user_ok = secrets.compare_digest(credentials.username.encode(), settings.admin_username.encode())
    pass_ok = secrets.compare_digest(credentials.password.encode(), settings.admin_password.encode())
    if not (user_ok and pass_ok):
        raise HTTPException(status_code=401, headers={"WWW-Authenticate": 'Basic realm="Admin"'})
    return credentials.username


def require_htmx(request: Request) -> None:
    # Browsers resend Basic credentials automatically, so state-changing requests
    # must carry a header a cross-site form cannot set (CSRF protection).
    if request.headers.get("HX-Request") != "true":
        raise HTTPException(status_code=400, detail="HTMX request required")


router = APIRouter(prefix="/admin", default_response_class=HTMLResponse, dependencies=[Depends(require_admin)])


@router.get("")
def leads(request: Request, status: str = "", db: Session = Depends(get_db)):
    query = select(ContactRequest).order_by(ContactRequest.created_at.desc())
    if status in LEAD_STATUSES:
        query = query.where(ContactRequest.status == status)
    rows = db.scalars(query.limit(500)).all()

    context = {"leads": rows, "statuses": LEAD_STATUSES, "choices": SERVICE_CHOICES, "current": status}
    if request.headers.get("HX-Request") == "true":
        return render(request, "admin/leads_table.html", **context)

    counts = dict(db.execute(select(ContactRequest.status, func.count()).group_by(ContactRequest.status)).all())
    subscriber_count = db.scalar(select(func.count()).select_from(Subscriber))
    return render(request, "admin/leads.html", counts=counts, subscriber_count=subscriber_count, **context)


@router.post("/leads/{lead_id}/status", dependencies=[Depends(require_htmx)])
def update_status(
    request: Request,
    lead_id: int,
    status: Annotated[str, Form()],
    db: Session = Depends(get_db),
):
    lead = db.get(ContactRequest, lead_id)
    if lead is None:
        raise HTTPException(status_code=404)
    if status not in LEAD_STATUSES:
        raise HTTPException(status_code=422, detail="Invalid status")
    lead.status = status
    db.commit()
    return render(request, "admin/lead_row.html", lead=lead, statuses=LEAD_STATUSES, choices=SERVICE_CHOICES)
