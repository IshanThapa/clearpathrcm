from datetime import date
from pathlib import Path

from fastapi import Request
from fastapi.templating import Jinja2Templates

from .config import settings
from .content import SERVICES

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
templates.env.globals.update(site=settings, nav_services=SERVICES.values(), current_year=date.today().year)
templates.env.filters["money"] = lambda value: f"${value:,.0f}"
templates.env.globals["icon"] = templates.env.get_template("macros.html").module.icon


def render(request: Request, template_name: str, /, status_code: int = 200, **context):
    return templates.TemplateResponse(request, template_name, context, status_code=status_code)
