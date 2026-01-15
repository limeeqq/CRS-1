import json
from typing import Optional

from DataLayer.orders import Orders
from DataLayer.dishes import Dishes
from DataLayer.ingredients import Ingredients

class FileManager:
    def __init__(self, filename: str, items_type) -> None:
        self._filename = filename
        self._items_type = items_type
    
    def serialize(self, new_items) -> None:
        new_items = [item.to_dict() for item in new_items]
        with open(self._filename, 'w', encoding='utf-8') as file:
            json.dump(new_items, file, indent=4)
    
    def deserialize(self) -> Optional[object]:
        try:
            with open(self._filename, 'r', encoding='utf-8') as file:
                text = file.read()
                if not text.strip():
                    # empty file -> return empty instance
                    return self._items_type()
                data = json.loads(text)
            # data can be a list or a single dict
            if isinstance(data, list):
                if not data:
                    return self._items_type()
                try:
                    # build from first element if possible
                    items = self._items_type.from_dict(data[0])
                    # add remaining entries if the object supports 'add'
                    for item in data[1:]:
                        if hasattr(items, "add"):
                            items.add(item)  # type: ignore
                    return items  # type: ignore
                except Exception:
                    return self._items_type()
            if isinstance(data, dict):
                try:
                    return self._items_type.from_dict(data)
                except Exception:
                    return self._items_type()
            return self._items_type()
        except FileNotFoundError:
            return self._items_type()
        except json.JSONDecodeError:
            # invalid JSON -> treat as empty
            return self._items_type()