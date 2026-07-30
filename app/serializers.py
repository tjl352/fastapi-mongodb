from datetime import datetime
from typing import Any


# Needed because MongoDB types like datetime are not valid JSON.
# Recursively converts datetimes and walks nested dicts/lists.
# Leaves strings, numbers, booleans, and None unchanged.
def serialize_value(value: Any) -> Any:
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, dict):
        return {key: serialize_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [serialize_value(item) for item in value]
    return value


# Needed to prepare a MongoDB resume document for an API response.
# Converts _id to a string, then JSON-safes the rest of the fields.
def serialize_resume(document: dict) -> dict:
    document["_id"] = str(document["_id"])
    return serialize_value(document)
