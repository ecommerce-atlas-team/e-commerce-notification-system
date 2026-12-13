from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from e_commerce_notification_system.app import build_app
from e_commerce_notification_system.controller.web import router


class StatusChange(BaseModel):
    status: str


@asynccontextmanager
async def lifespan(api):
    api.state.orders, api.state.worker, _ = build_app()
    api.state.worker.start()
    yield


api = FastAPI(title="E-commerce Notification System", lifespan=lifespan)
api.include_router(router)


@api.post("/orders/{order_id}/status", status_code=202)
def change_status(order_id: str, body: StatusChange):
    try:
        api.state.orders.change_status(order_id, body.status)
    except ValueError as error:
        raise HTTPException(400, str(error))
    except LookupError as error:
        raise HTTPException(404, str(error))
    return {"queued": True}


@api.get("/deliveries")
def deliveries():
    return [
        {
            "order_id": n.order_id,
            "channel": n.channel,
            "result": result,
            "attempts": attempts,
        }
        for n, result, attempts in api.state.worker.deliveries
    ]
