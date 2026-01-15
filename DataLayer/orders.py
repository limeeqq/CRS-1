from DataLayer.dishes import Dishes, Dish

class Orders:
    def __init__(self, dishes: 'Dishes' = None) -> None: # type: ignore
        self._orders: dict[int, dict] = self.__create_orders(dishes)
        self._total_price: float = self.__calculate_total_price(self._orders)
    
    @property
    def orders(self) -> dict[int, dict]:
        return self._orders

    def __create_orders(self, dishes: 'Dishes') -> dict:
        orders = {}
        count = 1
        if dishes is not None:
            for item in dishes.dishes.values():
                orders[count] = item
                count += 1
        return orders

    def __calculate_total_price(self, orders: dict[int, dict]) -> float:
        total = 0.0
        for item in orders.values():
            total += item.get('price', 0.0)
        return total

    def add(self, table_number: int, dish: 'Dish') -> None:
        self._orders[table_number].update(dish.to_dict())
        self._total_price: float = self.__calculate_total_price(self._orders)
    
    def del_order(self, table_number: int, dish_id: str) -> None:
        if table_number in self._orders:
            if dish_id in self._orders[table_number]:
                del self._orders[table_number][dish_id]
                self._total_price: float = self.__calculate_total_price(self._orders)

    def change_price(self, table_number: int, new_price: float) -> None:  
        if table_number in self._orders:
            for item in self._orders[table_number].values():
                item['price'] = new_price
            self._total_price: float = self.__calculate_total_price(self._orders)
    
    def change_table(self, old_table_number: int, new_table_number: int) -> None:
        if old_table_number in self._orders:
            self._orders[new_table_number] = self._orders.pop(old_table_number)
    
    def list_orders(self) -> list[dict]:
        return list(self._orders.values())
    
    def to_dict(self) -> dict[int, dict]:
        return self._orders
    
    @classmethod
    def from_dict(cls, data: dict[int, dict]) -> "Orders":
        orders = cls()
        orders._orders = data
        orders._total_price = orders.__calculate_total_price(data)
        return orders
