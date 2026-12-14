from e_commerce_notification_system.app import build_app
from e_commerce_notification_system.repository.order_repository import OrderRepository

repo = OrderRepository()
order_service, worker, queue = build_app(repo)

# queue 2 real orders per status
for status in ("shipped", "delivered", "canceled"):
    for order in repo.get_by_status(status)[:2]:
        order_service.change_status(order.order_id, status)

print("Events queued. Starting the worker...")
worker.start()
queue.join()  # wait until the queue is empty
print(f"Done: {len(worker.deliveries)} notifications processed.")
