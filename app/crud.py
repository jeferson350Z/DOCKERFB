from typing import Any, Dict, Iterable, List, Optional
from pymongo.collection import Collection

def create_many(col: Collection, docs: Iterable[Dict[str, Any]]) -> List[str]:
    result = col.insert_many(list(docs))
    return [str(_id) for _id in result.inserted_ids]

def find_many(col: Collection, filtro: Optional[Dict[str, Any]] = None):
    return list(col.find(filtro or {}))

def update_one(col: Collection, filtro: Dict[str, Any], update: Dict[str, Any]) -> int:
    return col.update_one(filtro, update).modified_count

def delete_one(col: Collection, filtro: Dict[str, Any]) -> int:
    return col.delete_one(filtro).deleted_count

def drop_collection(col: Collection) -> None:
    col.drop()
