from e_commerce_notification_system.repository.order_repository import OrderRepository

repo = OrderRepository()
orders = repo.get_all()
print("orders:", len(orders))
print(orders[0])
print("shipped:", len(repo.get_by_status("shipped")))