from pathlib import Path

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from e_commerce_notification_system.service.templates import TEMPLATES

router = APIRouter()
views = Jinja2Templates(directory=Path(__file__).parent.parent / "view" / "templates")


@router.get("/")
def home(request: Request):
    state = request.app.state
    return views.TemplateResponse(request, "index.html", {
        "orders": state.orders.list_orders(limit=10),
        "statuses": list(TEMPLATES),
        "deliveries": state.worker.deliveries,
    })


@router.post("/ui/status")
def change_status(request: Request, order_id: str = Form(), status: str = Form()):
    try:
        request.app.state.orders.change_status(order_id, status)
    except ValueError as error:
        raise HTTPException(400, str(error))
    except LookupError as error:
        raise HTTPException(404, str(error))
    return RedirectResponse("/", status_code=303)
