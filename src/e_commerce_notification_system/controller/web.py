from pathlib import Path

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from e_commerce_notification_system.service.templates import TEMPLATES

router = APIRouter()
views = Jinja2Templates(directory=Path(__file__).parent.parent / "view" / "templates")


@router.get("/")
def home(request: Request, page: int = 1, q: str = "", status: str = ""):
    state = request.app.state
    per_page = 20
    orders, total = state.orders.list_orders(page, per_page, status, q.strip())
    return views.TemplateResponse(request, "index.html", {
        "orders": orders,
        "total": total,
        "page": page,
        "pages": max(1, -(-total // per_page)),
        "q": q,
        "filter_status": status,
        "all_statuses": ["approved", "canceled", "created", "delivered", "invoiced",
                         "processing", "shipped", "unavailable"],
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
