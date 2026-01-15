from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Dict, List, Optional
import uuid

# instead of Interface, we define the Dish dataclass directly
@dataclass
class Dish:
    name: str
    price: float
    prep_time: int
    ingredients: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict:
        """Return a JSON-serializable dict for the dish."""
        return asdict(self)
    
    def get(self, key: str, default=None):
        return getattr(self, key, default)

class Dishes:
    def __init__(self, dishes: Optional[List[Dish]] = None) -> None:
        self._dishes: Dict[str, Dish] = {}
        if dishes:
            for dish in dishes:
                self._dishes[str(uuid.uuid4())] = dish

    @property
    def dishes(self) -> Dict[str, Dish]:
        return self._dishes
    # Create
    def add(self, dish_name: str, dish_price: float, prep_time: int,
                 ingredients: Optional[List[str]] = None) -> Dish:
        """Add a new dish and return the created Dish object.

        Raises ValueError for invalid inputs.
        """

        if not dish_name or not isinstance(dish_name, str):
            raise ValueError("name must be a non-empty string")
        if dish_price < 0:
            raise ValueError("price must be non-negative")
        if prep_time < 0:
            raise ValueError("prep_time must be non-negative")

        dish_id = str(uuid.uuid4())
        ingredients = list(ingredients) if ingredients else []
        dish = Dish(name=dish_name, price=float(dish_price),
                    prep_time=int(prep_time), ingredients=ingredients)
        self._dishes[dish_id] = dish
        return dish

    # Delete
    def remove_dish(self, dish_id: str) -> bool:
        """Remove a dish by id. Returns True if removed, False if not found."""
        agfa =  bool(self._dishes.pop(dish_id, None))
        print("Dishes after removal:", self._dishes)
        return agfa

    # Update (partial)
    def update_dish(self, dish_id: str, *, name: Optional[str] = None,
                    price: Optional[float] = None,
                    prep_time: Optional[int] = None) -> Dish:
        """Update basic fields of a dish and return the updated Dish.

        Only provided fields are changed. Raises KeyError if dish not
        found, ValueError for invalid values.
        """

        dish = self._get_dish_or_raise(dish_id)
        if name is not None:
            if not name:
                raise ValueError("name must be a non-empty string")
            dish.name = name
        if price is not None:
            if price < 0:
                raise ValueError("price must be non-negative")
            dish.price = float(price)
        if prep_time is not None:
            if prep_time < 0:
                raise ValueError("prep_time must be non-negative")
            dish.prep_time = int(prep_time)
        return dish

    # Ingredients management
    def add_ingredient(self, dish_id: str, ingredient: str) -> bool:
        """Add an ingredient to a dish. Returns True if added, False if
        already present.
        """

        dish = self._get_dish_or_raise(dish_id)
        if ingredient in dish.ingredients:
            return False
        dish.ingredients.append(ingredient)
        return True

    def remove_ingredient(self, dish_id: str, ingredient: str) -> bool:
        """Remove an ingredient from a dish. Returns True if removed,
        False if not present.
        """

        dish = self._get_dish_or_raise(dish_id)
        try:
            dish.ingredients.remove(ingredient)
            return True
        except ValueError:
            return False

    # Read
    def get_dish_info(self, dish_id: str) -> Dict:
        """Return a serializable dict with dish information.

        Raises KeyError if dish not found.
        """

        dish = self._get_dish_or_raise(dish_id)
        return dish.to_dict()

    def list_dishes(self) -> List[Dict]:
        """Return a list of all dishes as dicts."""
        return [d.to_dict() for d in self._dishes.values()]

    # Internal helpers
    def _get_dish_or_raise(self, dish_id: str) -> Dish:
        dish = self._dishes.get(dish_id)
        if dish is None:
            raise KeyError(f"Dish with id {dish_id} not found")
        return dish

    def change_dish_attributes(self, dish_id: str, attribute:str, new_value) -> None:
        dish = self._get_dish_or_raise(dish_id)
        if not hasattr(dish, attribute):
            raise ValueError(f"Dish has no attribute '{attribute}'")
        setattr(dish, attribute, new_value)
    
    def add_ingredient_to_dish(self, dish_id: str, ingredient: str) -> None:
        dish = self._get_dish_or_raise(dish_id)
        if ingredient not in dish.ingredients:
            dish.ingredients.append(ingredient)
        
    
    def del_ingredient_from_dish(self, dish_id: str, ingredient: str) -> None:
        dish = self._get_dish_or_raise(dish_id)
        if ingredient in dish.ingredients:
            dish.ingredients.remove(ingredient)

    def to_dict(self) -> Dict[str, Dict]:
        return {dish_id: dish.to_dict() for dish_id, dish in self._dishes.items()}

    @classmethod
    def from_dict(cls, data: Dict[str, Dict]) -> "Dishes":
        """
        Restore Dishes from a mapping id -> dish_dict, preserving original ids.
        """
        obj = cls()
        obj._dishes = {}
        for dish_id, dish_data in data.items():
            dish = Dish(
                name=dish_data["name"],
                price=dish_data["price"],
                prep_time=dish_data["prep_time"],
                ingredients=dish_data.get("ingredients", []),
            )
            obj._dishes[str(dish_id)] = dish
        return obj
