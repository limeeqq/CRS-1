# python -m unittest discover -s Tests -p "test_*.py"
import unittest
from DataLayer.dishes import Dishes, Dish


class TestDishes(unittest.TestCase):
    def setUp(self):
        self.dishes = Dishes()
        # add a sample dish and capture its id from internal mapping
        _ = self.dishes.add("Pasta", 12.5, 15, ingredients=["tomato", "basil"])
        self.dish_id = next(iter(self.dishes.dishes.keys()))
        self.dish_obj = self.dishes.dishes[self.dish_id]

    def test_add_and_list(self):
        self.dishes.add("Pizza", 15.0, 20, ingredients=["cheese"])
        self.assertEqual(len(self.dishes.dishes), 2)
        listed = self.dishes.list_dishes()
        names = {d["name"] for d in listed}
        self.assertIn("Pasta", names)
        self.assertIn("Pizza", names)

    def test_add_invalid_inputs(self):
        with self.assertRaises(ValueError):
            self.dishes.add("", 5.0, 10)
        with self.assertRaises(ValueError):
            self.dishes.add("BadPrice", -1.0, 10)
        with self.assertRaises(ValueError):
            self.dishes.add("BadPrep", 3.0, -5)

    def test_remove_dish(self):
        removed = self.dishes.remove_dish(self.dish_id)
        self.assertTrue(removed)
        self.assertNotIn(self.dish_id, self.dishes.dishes)
        removed_again = self.dishes.remove_dish(self.dish_id)
        self.assertFalse(removed_again)

    def test_update_dish_and_errors(self):
        updated = self.dishes.update_dish(self.dish_id, name="Spaghetti", price=13.0,
                                         prep_time=18)
        self.assertEqual(updated.name, "Spaghetti")
        self.assertEqual(updated.price, 13.0)
        self.assertEqual(updated.prep_time, 18)
        with self.assertRaises(KeyError):
            self.dishes.update_dish("non-existent-id", name="X")

    def test_ingredient_management_returns(self):
        # add_ingredient returns True first time, False if already present
        added = self.dishes.add_ingredient(self.dish_id, "cheese")
        self.assertTrue(added)
        added_again = self.dishes.add_ingredient(self.dish_id, "cheese")
        self.assertFalse(added_again)
        removed = self.dishes.remove_ingredient(self.dish_id, "cheese")
        self.assertTrue(removed)
        removed_non = self.dishes.remove_ingredient(self.dish_id, "does-not-exist")
        self.assertFalse(removed_non)

    def test_ingredient_management_void_methods(self):
        # add_ingredient_to_dish / del_ingredient_from_dish do not return value
        self.dishes.add_ingredient_to_dish(self.dish_id, "olive")
        self.assertIn("olive", self.dish_obj.ingredients)
        self.dishes.del_ingredient_from_dish(self.dish_id, "olive")
        self.assertNotIn("olive", self.dish_obj.ingredients)

    def test_change_dish_attributes(self):
        self.dishes.change_dish_attributes(self.dish_id, "name", "Ravioli")
        self.assertEqual(self.dish_obj.name, "Ravioli")
        with self.assertRaises(ValueError):
            self.dishes.change_dish_attributes(self.dish_id, "no_such_attr", 123)

    def test_get_dish_info_and_to_from_dict(self):
        info = self.dishes.get_dish_info(self.dish_id)
        self.assertIsInstance(info, dict)
        self.assertEqual(info["name"], self.dish_obj.name)
        # roundtrip via to_dict / from_dict
        data = self.dishes.to_dict()
        restored = Dishes.from_dict(data)
        self.assertEqual(set(restored.dishes.keys()), set(self.dishes.dishes.keys()))
        restored_info = restored.get_dish_info(self.dish_id)
        self.assertEqual(restored_info["name"], info["name"])
        self.assertEqual(restored_info["price"], info["price"])


if __name__ == "__main__":
    unittest.main()