import os

from pymongo import MongoClient
from pymongo.collection import Collection

# Mongo settings from env (.env / Docker); defaults avoid hardcoding passwords in source.
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://host.docker.internal:27017")
DB_NAME = os.getenv("MONGODB_DB", "profiles_db")
COLLECTION_NAME = os.getenv("MONGODB_COLLECTION", "resumes")


# Provides the MongoDB collection so route handlers can query resumes.
def get_collection() -> Collection:
    client = MongoClient(MONGODB_URL)
    return client[DB_NAME][COLLECTION_NAME]
