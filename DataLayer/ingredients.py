from typing import Protocol, runtime_checkable

# Polymorphic
@runtime_checkable
class IIngredients(Protocol):
    @property
    def ingredients(self) -> list[str]:
        ...
    
    @ingredients.setter
    def ingredients(self, value: list[str]) -> None:
        ...
    
    def add(self, ingredient: str) -> None:
        ...
    
    def remove_ingredient(self, ingredient: str) -> None:
        ...
    
    def change_ingredient(self, old_ingredient: str, new_ingredient: str) -> None:
        ...
    
    def show_all_ingredients(self) -> None:
        ...

class Ingredients(IIngredients):
    def __init__(self, ingredients: list[str] = None) -> None:  # type: ignore
        self._ingredients: list[str] = ingredients if ingredients is not None else []
    
    @property
    def ingredients(self) -> list[str]:
        return self._ingredients
    
    @ingredients.setter
    def ingredients(self, value: list[str]) -> None:
        if not type(value) is list and not all(isinstance(i, str) for i in value):
            raise TypeError("Ingredients must be a list of strings.")
        self._ingredients = value
    
    def add(self, ingredient: str) -> None:
        self._ingredients.append(ingredient)
    
    def remove_ingredient(self, ingredient: str) -> None:
        self._ingredients.remove(ingredient)
    
    def change_ingredient(self, old_ingredient: str, new_ingredient: str) -> None:
        if  not type(old_ingredient) is str or not type(new_ingredient) is str:
            raise TypeError("Ingredients must be strings.")
        if not old_ingredient in self._ingredients:
            raise ValueError("Old ingredient not found in the list.")
        index = self._ingredients.index(old_ingredient)
        self._ingredients[index] = new_ingredient
    
    def to_dict(self) -> list:
        return self._ingredients
    
    @classmethod
    def from_dict(cls, data: list) -> "Ingredients":
        return cls(ingredients=data)
    
    def show_all_ingredients(self) -> None:
        for ingredient in self._ingredients:
            print(ingredient)

    def __str__(self) -> str:
        return f"Ingredients({self._ingredients})"