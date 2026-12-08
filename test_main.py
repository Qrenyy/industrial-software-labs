import unittest

from main import add_item, count, is_full, remove_item


class InventoryTests(unittest.TestCase):
    def test_adds_and_accumulates_items(self):
        inv = {}
        add_item(inv, "potion")
        add_item(inv, "potion", 2)
        self.assertEqual(count(inv, "potion"), 3)

    def test_returns_zero_for_missing_items(self):
        self.assertEqual(count({"key": 1}, "potion"), 0)

    def test_removes_part_of_a_stack(self):
        inv = {"potion": 4}
        remove_item(inv, "potion")
        self.assertEqual(inv, {"potion": 3})

    def test_removing_last_item_clears_the_entry(self):
        inv = {"key": 1}
        remove_item(inv, "key")
        self.assertEqual(inv, {})

    def test_remove_too_many_does_not_change_inventory(self):
        inv = {"potion": 2}
        with self.assertRaisesRegex(ValueError, "not enough items"):
            remove_item(inv, "potion", 3)
        self.assertEqual(inv, {"potion": 2})

    def test_nonpositive_quantities_leave_inventory_unchanged(self):
        inv = {"key": 1}
        for operation in (add_item, remove_item):
            for qty in (0, -1):
                with self.subTest(operation=operation.__name__, qty=qty):
                    with self.assertRaisesRegex(ValueError, "quantity must be positive"):
                        operation(inv, "key", qty)
                    self.assertEqual(inv, {"key": 1})

    def test_fullness_uses_total_quantity(self):
        inv = {"key": 1, "potion": 2}
        self.assertFalse(is_full(inv, 4))
        self.assertTrue(is_full(inv, 3))
        self.assertTrue(is_full(inv, 2))
