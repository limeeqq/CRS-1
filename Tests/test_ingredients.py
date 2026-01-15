import io
import sys
import unittest
from DataLayer.ingredients import Ingredients, IIngredients

class TestIngredients(unittest.TestCase):
    def test_implements_protocol(self):
        ing = Ingredients()
        self.assertIsInstance(ing, IIngredients)

    def test_default_constructor_and_str(self):
        ing = Ingredients()
        self.assertEqual(ing.ingredients, [])
        self.assertEqual(str(ing), "Ingredients([])")

    def test_init_with_list_and_to_from_dict(self):
        data = ["salt", "pepper"]
        ing = Ingredients(ingredients=data)
        self.assertEqual(ing.ingredients, data)
        self.assertEqual(ing.to_dict(), data)
        new = Ingredients.from_dict(data)
        self.assertEqual(new.ingredients, data)

    def test_add_and_remove(self):
        ing = Ingredients()
        ing.add("sugar")
        self.assertIn("sugar", ing.ingredients)
        ing.remove_ingredient("sugar")
        self.assertNotIn("sugar", ing.ingredients)
        with self.assertRaises(ValueError):
            ing.remove_ingredient("not-present")

    def test_change_ingredient_success_and_errors(self):
        ing = Ingredients(ingredients=["apple", "banana"])
        ing.change_ingredient("apple", "apricot")
        self.assertIn("apricot", ing.ingredients)
        self.assertNotIn("apple", ing.ingredients)

        with self.assertRaises(TypeError):
            ing.change_ingredient(1, "one")  # old ingredient not a str

        with self.assertRaises(TypeError):
            ing.change_ingredient("banana", 2)  # new ingredient not a str

        with self.assertRaises(ValueError):
            ing.change_ingredient("nonexistent", "x")

    def test_show_all_ingredients_prints_each_item(self):
        data = ["a", "b", "c"]
        ing = Ingredients(ingredients=data)
        captured = io.StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = captured
            ing.show_all_ingredients()
        finally:
            sys.stdout = old_stdout
        self.assertEqual(captured.getvalue(), "a\nb\nc\n")

    def test_setter_assigns_list_of_strings(self):
        ing = Ingredients()
        ing.ingredients = ["x", "y"]
        self.assertEqual(ing.ingredients, ["x", "y"])


if __name__ == "__main__":
    unittest.main()