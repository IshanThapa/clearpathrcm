from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse

from ..content import FAQS, PROCESS, SERVICE_CHOICES, SERVICES, SPECIALTIES
from ..database import db_is_healthy
from ..estimator import default_estimate
from ..ratelimit import redis_is_healthy
from ..templating import render

router = APIRouter(default_response_class=HTMLResponse)


@router.get("/")
def home(request: Request):
    return render(
        request,
        "pages/home.html",
        services=SERVICES.values(),
        process=PROCESS,
        faqs=FAQS,
        specialties=SPECIALTIES,
        estimate=default_estimate(),
    )


@router.get("/services")
def services(request: Request):
    return render(request, "pages/services.html", services=SERVICES.values(), process=PROCESS)


@router.get("/services/{slug}")
def service_detail(request: Request, slug: str):
    service = SERVICES.get(slug)
    if service is None:
        raise HTTPException(status_code=404)
    others = [s for s in SERVICES.values() if s["slug"] != slug]
    return render(request, "pages/service_detail.html", service=service, others=others)


@router.get("/about")
def about(request: Request):
    return render(request, "pages/about.html", specialties=SPECIALTIES)


@router.get("/contact")
def contact(request: Request, service: str = ""):
    form = {"service_interest": service if service in SERVICE_CHOICES else ""}
    return render(request, "pages/contact.html", form=form, errors={}, choices=SERVICE_CHOICES)


@router.get("/privacy")
def privacy(request: Request):
    return render(request, "pages/privacy.html")


@router.get("/hipaa")
def hipaa(request: Request):
    return render(request, "pages/hipaa.html")


@router.get("/terms")
def terms(request: Request):
    return render(request, "pages/terms.html")


@router.get("/healthz", response_class=JSONResponse)
def healthz():
    db_ok, redis_ok = db_is_healthy(), redis_is_healthy()
    return JSONResponse(
        {"database": db_ok, "redis": redis_ok},
        status_code=200 if db_ok else 503,
    )
