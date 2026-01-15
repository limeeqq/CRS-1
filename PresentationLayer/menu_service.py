from typing import Optional

from BusinessLayer.entity_manipulations import (
    IngredientManager,
    DishesManager,
    OrdersManager,
    SearchManager,
)
from DataLayer.dishes import Dish


class Menu:
    """Simple CLI menu with 4 side-menus using managers from BusinessLayer.entity_manipulations."""

    def __init__(
        self,
        ingredients_file: str,
        dishes_file: str,
        orders_file: str,
    ) -> None:
        self._ingredient_mgr = IngredientManager(ingredients_file, dishes_file)
        self._dishes_mgr = DishesManager(dishes_file)
        self._orders_mgr = OrdersManager(orders_file)
        self._search_mgr = SearchManager(ingredients_file, orders_file)

    def run(self) -> None:
        while True:
            print("\nMain menu:\n1) Ingredients\n2) Dishes\n3) Orders\n4) Search\nq) Quit")
            choice = input("Choose: ").strip().lower()
            if choice == "1":
                self._ingredients_menu()
            elif choice == "2":
                self._dishes_menu()
            elif choice == "3":
                self._orders_menu()
            elif choice == "4":
                self._search_menu()
            elif choice == "q":
                break
            else:
                print("Unknown option")

    def _ingredients_menu(self) -> None:
        while True:
            print("\nIngredients menu:\n1) Show all\n2) Add\n3) Remove\n4) Change\nb) Back")
            c = input("Choose: ").strip().lower()
            if c == "1":
                print(self._ingredient_mgr.show_all_ingredients())
            elif c == "2":
                ing = input("Ingredient name: ").strip()
                if ing:
                    self._ingredient_mgr.add_ingredient(ing)
                    print("Added")
            elif c == "3":
                ing = input("Ingredient name to remove: ").strip()
                if ing:
                    try:
                        self._ingredient_mgr.remove_ingredient(ing)
                        print("Removed")
                    except ValueError as e:
                        print("Error:", e)
            elif c == "4":
                old = input("Old name: ").strip()
                new = input("New name: ").strip()
                if old and new:
                    self._ingredient_mgr.change_ingredient(old, new)
                    print("Changed")
            elif c == "b":
                return
            else:
                print("Unknown option")

    def _dishes_menu(self) -> None:
        while True:
            print(
                "\nDishes menu:\n1) Add dish\n2) Remove dish\n3) Change attribute\n4) Add ingredient to dish\n5) Remove ingredient from dish\n6) Get dish info\nb) Back"
            )
            c = input("Choose: ").strip().lower()
            if c == "1":
                name = input("Name: ").strip()
                price = float(input("Price: ").strip() or 0)
                prep = int(input("Prep time (min): ").strip() or 0)
                ings = input("Ingredients (comma separated): ").strip()
                ingredients = [s.strip() for s in ings.split(",")] if ings else []
                self._dishes_mgr.add_dish(name, price, prep, ingredients)
                print("Dish added")
            elif c == "2":
                did = input("Dish id to remove: ").strip()
                if did:
                    self._dishes_mgr.remove_dish(did)
                    print("Removed (if existed)")
            elif c == "3":
                did = input("Dish id: ").strip()
                attr = input("Attribute (name/price/prep_time): ").strip()
                val = input("New value: ").strip()
                if did and attr and val:
                    # convert types for known attributes
                    new_val: Optional[object] = val
                    if attr == "price":
                        new_val = float(val)
                    elif attr in ("prep_time", "prep_time"):
                        new_val = int(val)
                    self._dishes_mgr.change_dish_atribute(did, attr, new_val)
                    print("Changed")
            elif c == "4":
                did = input("Dish id: ").strip()
                ing = input("Ingredient to add: ").strip()
                if did and ing:
                    self._dishes_mgr.add_ingredient_to_dish(did, ing)
                    print("Added")
            elif c == "5":
                did = input("Dish id: ").strip()
                ing = input("Ingredient to remove: ").strip()
                if did and ing:
                    self._dishes_mgr.remove_ingredient_from_dish(did, ing)
                    print("Removed")
            elif c == "6":
                did = input("Dish id: ").strip()
                if did:
                    info = self._dishes_mgr.get_dish_info(did)
                    print(info)
            elif c == "b":
                return
            else:
                print("Unknown option")

    def _orders_menu(self) -> None:
        while True:
            print(
                "\nOrders menu:\n1) Add order\n2) Remove order item\n3) Change order price (total)\n4) Change order table\n5) List orders\nb) Back"
            )
            c = input("Choose: ").strip().lower()
            if c == "1":
                table = int(input("Table number: ").strip() or 0)
                dish_id = input("Dish id to add: ").strip()
                if not dish_id:
                    print("Missing dish id"); continue
                # get dish info and build Dish object for OrdersManager.add_order
                try:
                    dish_info = self._dishes_mgr.get_dish_info(dish_id)
                except Exception as e:
                    print("Dish not found:", e); continue
                dish_obj = Dish(
                    name=dish_info.get("name", ""),
                    price=float(dish_info.get("price", 0.0)),
                    prep_time=int(dish_info.get("prep_time", 0)),
                    ingredients=dish_info.get("ingredients", []),
                )
                self._orders_mgr.add_order(table, dish_obj)
                print("Order added")
            elif c == "2":
                table = int(input("Table number: ").strip() or 0)
                dish_id = input("Dish id to remove: ").strip()
                if dish_id:
                    self._orders_mgr.remove_order(table, dish_id)
                    print("Removed (if existed)")
            elif c == "3":
                table = int(input("Table number: ").strip() or 0)
                price = float(input("New total price: ").strip() or 0)
                self._orders_mgr.change_order_price(table, price)
                print("Price updated")
            elif c == "4":
                old = int(input("Old table number: ").strip() or 0)
                new = int(input("New table number: ").strip() or 0)
                self._orders_mgr.change_order_table(old, new)
                print("Table changed")
            elif c == "5":
                orders = self._orders_mgr.list_orders()
                print("Orders:", orders)
            elif c == "b":
                return
            else:
                print("Unknown option")

    def _search_menu(self) -> None:
        while True:
            print("\nSearch menu:\n1) Search ingredient\n2) Search orders by dish name\nb) Back")
            c = input("Choose: ").strip().lower()
            if c == "1":
                keyword = input("Keyword: ").strip()
                print(self._search_mgr.search_ingredient(keyword))
            elif c == "2":
                keyword = input("Keyword: ").strip()
                print(self._search_mgr.search_orders(keyword))
            elif c == "b":
                return
            else:
                print("Unknown option")
