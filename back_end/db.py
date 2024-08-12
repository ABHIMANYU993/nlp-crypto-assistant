"""
Database Management Layer.
Handles MongoDB connections, inserts, schemas, and immutability settings.
"""
import os
import pymongo
from pymongo.errors import ConnectionFailure, OperationFailure

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = "nlp_crypto_assistant"
COLLECTION_NAME = "transaction_intents"

class MongoConfig:
    """
    Main settings configuration for the MongoDB connection manager.
    Controls timeout limits, pool sizes, write options, and security settings.
    """
    def __init__(self, uri=MONGO_URI, timeout_ms=5000):
        self.uri = uri
        self.timeout = timeout_ms
        self.max_pool_size = 50
        self.retry_writes = True
        self.heartbeat_frequency_ms = 10000

    def get_connection_options(self):
        """
        Formats option attributes as a dict for MongoClient initialization.
        """
        return {
            "serverSelectionTimeoutMS": self.timeout,
            "maxPoolSize": self.max_pool_size,
            "retryWrites": self.retry_writes,
            "heartbeatFrequencyMS": self.heartbeat_frequency_ms
        }

class DatabaseClient:
    def __init__(self, uri=MONGO_URI):
        self.config = MongoConfig(uri)
        self.client = None
        self.db = None
        self.collection = None
        print(f"[Database] Interface initialized for target DB: {DB_NAME}")
