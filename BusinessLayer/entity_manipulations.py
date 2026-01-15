from DataLayer.dishes import Dish, Dishes
from DataLayer.ingredients import Ingredients
from DataLayer.file_iteration import FileManager
from DataLayer.orders import Orders

class IngredientManager:
    def __init__(self, ingredients_file_name: str, dishes_file_name: str) -> None:
        self._ingredient_file_manager = FileManager(ingredients_file_name, Ingredients)
        self._dishes_file_manager = FileManager(dishes_file_name, Dishes)
    
    def add_ingredient(self, ingredient: str) -> None:
        ingredients: Ingredients = self._ingredient_file_manager.deserialize() # type: ignore
        print("Ingredients:", ingredients, "type(ingredients):", type(ingredients))
        if ingredients and ingredient not in ingredients.ingredients:
            ingredients.add(ingredient)
            self._ingredient_file_manager.serialize([ingredients])
        else:
            self._ingredient_file_manager.serialize([Ingredients()])
    
    def remove_ingredient(self, ingredient: str) -> None:
        dishes: Dishes = self._dishes_file_manager.deserialize() # type: ignore
        for dish in dishes.dishes.values():
            if ingredient in dish.ingredients:
                raise ValueError("Ingredient is used in a dish and cannot be removed.")
        ingredients: Ingredients = self._ingredient_file_manager.deserialize() # type: ignore
        if ingredient in ingredients.ingredients:
            ingredients.remove_ingredient(ingredient)
            self._ingredient_file_manager.serialize([ingredients])
        else:
            raise ValueError("Ingredient not found.")

    def change_ingredient(self, old_ingredient: str, new_ingredient: str) -> None:
        ingredients: Ingredients = self._ingredient_file_manager.deserialize() # type: ignore
        ingredients.change_ingredient(old_ingredient, new_ingredient)
        self._ingredient_file_manager.serialize([ingredients])

    def show_all_ingredients(self) -> list[str]:
        ingredients: Ingredients = self._ingredient_file_manager.deserialize() # type: ignore
        if not ingredients:
            return []
        
        return ingredients.ingredients

class DishesManager:
    def __init__(self, dishes_file_name: str) -> None:
        self._dishes_file_manager = FileManager(dishes_file_name, Dishes)

    def add_dish(self, name: str, price: float, prep_time: int, ingredients: list[str]) -> None:
        dishes: Dishes = self._dishes_file_manager.deserialize()  # type: ignore
        dishes.add(dish_name=name, dish_price=price, prep_time=prep_time, ingredients=ingredients)
        self._dishes_file_manager.serialize([dishes])

    def remove_dish(self, dish_id: str) -> None:
        dishes: Dishes = self._dishes_file_manager.deserialize()  # type: ignore
        dishes.remove_dish(dish_id=dish_id)
        self._dishes_file_manager.serialize([dishes])

    def change_dish_atribute(self, dish_id: str, attribute: str, new_value) -> None:
        dishes: Dishes = self._dishes_file_manager.deserialize()  # type: ignore
        dishes.change_dish_attributes(dish_id=dish_id, attribute=attribute, new_value=new_value)
        self._dishes_file_manager.serialize([dishes])
    
    def add_ingredient_to_dish(self, dish_id: str, ingredient: str) -> None:
        dishes: Dishes = self._dishes_file_manager.deserialize()  # type: ignore
        dishes.add_ingredient_to_dish(dish_id=dish_id, ingredient=ingredient)
        self._dishes_file_manager.serialize([dishes])
    
    def remove_ingredient_from_dish(self, dish_id: str, ingredient: str) -> None:
        dishes: Dishes = self._dishes_file_manager.deserialize()  # type: ignore
        dishes.del_ingredient_from_dish(dish_id=dish_id, ingredient=ingredient)
        self._dishes_file_manager.serialize([dishes])

    def get_dish_info(self, dish_id: str) -> dict:
        dishes: Dishes = self._dishes_file_manager.deserialize()  # type: ignore
        return dishes.get_dish_info(dish_id=dish_id)

class OrdersManager:
    def __init__(self, orders_file_name: str) -> None:
        self._orders_file_manager = FileManager(orders_file_name, Orders)

    def add_order(self, table_number: int, dish: Dish) -> None:
        orders: Orders = self._orders_file_manager.deserialize()  # type: ignore
        orders.add(table_number=table_number, dish=dish)
        self._orders_file_manager.serialize([orders])

    def remove_order(self, table_number: int, dish_id: str) -> None:
        orders: Orders = self._orders_file_manager.deserialize()  # type: ignore
        orders.del_order(table_number=table_number, dish_id=dish_id)
        self._orders_file_manager.serialize([orders])

    def change_order_price(self, table_number: int, new_price: float) -> None:
        orders: Orders = self._orders_file_manager.deserialize()  # type: ignore
        orders.change_price(table_number=table_number, new_price=new_price)
        self._orders_file_manager.serialize([orders])

    def change_order_table(self, old_table_number: int, new_table_number: int) -> None:
        orders: Orders = self._orders_file_manager.deserialize()  # type: ignore
        orders.change_table(old_table_number=old_table_number, new_table_number=new_table_number)
        self._orders_file_manager.serialize([orders])

    def list_orders(self) -> list[dict]:
        orders: Orders = self._orders_file_manager.deserialize()  # type: ignore
        return orders.list_orders()

class SearchManager:
    def __init__(self, ingredients_file_name: str, orders_file_name: str) -> None:
        self._ingredient_file_manager = FileManager(ingredients_file_name, Ingredients)
        self._orders_file_manager = FileManager(orders_file_name, Orders)

    def search_ingredient(self, keyword: str) -> list[str]:
        ingredients: Ingredients = self._ingredient_file_manager.deserialize()  # type: ignore
        return [ing for ing in ingredients.ingredients if keyword.lower() in ing.lower()]

    def search_orders(self, keyword: str) -> list[dict]:
        orders: Orders = self._orders_file_manager.deserialize()  # type: ignore
        result = []
        for order in orders.list_orders():
            for item in order.values():
                if keyword.lower() in item.get('name', '').lower():
                    result.append(order)
                    break
        return result
