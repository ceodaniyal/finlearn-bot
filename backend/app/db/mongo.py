from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

def get_mongo_client() -> MongoClient:
    """
    Create and return a MongoDB client.
    Reads MONGO_URI from environment variables.
    """
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    return MongoClient(mongo_uri)
