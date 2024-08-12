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

    def connect(self):
        """
        Establishes database connection and configures security indices.
        """
        print(f"[Database] Connecting to MongoDB at {self.config.uri.split('@')[-1]}...")
        try:
            self.client = pymongo.MongoClient(
                self.config.uri,
                serverSelectionTimeoutMS=self.config.timeout,
                maxPoolSize=self.config.max_pool_size,
                retryWrites=self.config.retry_writes
            )
            self.client.admin.command('ping')
            self.db = self.client[DB_NAME]
            self.collection = self.db[COLLECTION_NAME]
            
            # Unique constraints and query optimizations
            self.collection.create_index("transaction_id", unique=True)
            self.collection.create_index("timestamp")
            
            print("[Database] MongoDB connection established and indexed.")
            return True
        except ConnectionFailure as e:
            print(f"[Database] Connection failure: {e}")
            return False
            
    def is_connected(self):
        """
        Runs active check by pinging admin server.
        """
        if not self.client:
            return False
        try:
            self.client.admin.command('ping')
            return True
        except Exception:
            return False

    def insert_transaction_intent(self, payload: dict) -> bool:
        """
        Stores the structured payload into the database collection.
        """
        if self.collection is None:
            raise RuntimeError("Database is not connected.")
            
        try:
            result = self.collection.insert_one(payload)
            print(f"[Database] Payload stored successfully with ID: {result.inserted_id}")
            return True
        except OperationFailure as e:
            print(f"[Database] MongoDB write operation failed: {e}")
            return False
        except Exception as e:
            print(f"[Database] Unexpected error during write: {e}")
            return False
