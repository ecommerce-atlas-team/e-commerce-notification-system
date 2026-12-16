import unittest

from e_commerce_notification_system.model.order import Order
from e_commerce_notification_system.service.order_service import OrderService


class FakeRepo:
    def __init__(self):
        self.orders = [
            Order(f"id{i}", "c", None, None, "shipped" if i % 2 else "delivered",
                  None, None, 0, None, None)
            for i in range(45)
        ]

    def get_all(self):
        return self.orders


class PagingTest(unittest.TestCase):
    def setUp(self):
        self.service = OrderService(FakeRepo(), events=None)

    def test_first_page_has_20_and_total(self):
        orders, total = self.service.list_orders(page=1, per_page=20)
        self.assertEqual((len(orders), total), (20, 45))

    def test_last_page_has_remaining(self):
        orders, _ = self.service.list_orders(page=3, per_page=20)
        self.assertEqual(len(orders), 5)

    def test_filter_by_status_and_search(self):
        _, shipped = self.service.list_orders(status="shipped")
        self.assertEqual(shipped, 22)
        orders, total = self.service.list_orders(search="id44")
        self.assertEqual((total, orders[0].order_id), (1, "id44"))


if __name__ == "__main__":
    unittest.main()
