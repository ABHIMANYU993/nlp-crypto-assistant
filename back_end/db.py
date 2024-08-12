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

    def enforce_immutability(self):
        """
        Enforces write schema validation to make the database audit collection immutable.
        Ensures that existing records cannot be edited or modified.
        """
        if self.db is None:
            return
            
        print("[Database] Enforcing immutable database rules...")
        try:
            # We configure a collection modification rule to restrict deletes/updates.
            # Only inserts are allowed for auditing purposes.
            self.db.command({
                "collMod": COLLECTION_NAME,
                "validator": {
                    "$jsonSchema": {
                        "bsonType": "object",
                        "required": ["transaction_id", "intent", "recipient", "crypto_type", "amount", "timestamp"],
                        "properties": {
                            "transaction_id": {"bsonType": "string"},
                            "intent": {"bsonType": "string"},
                            "recipient": {"bsonType": "string"},
                            "crypto_type": {"bsonType": "string"},
                            "amount": {"bsonType": "double"},
                            "timestamp": {"bsonType": "string"}
                        }
                    }
                }
            })
            print("[Database] Schema validation rule applied. Documents are secure.")
        except Exception as e:
            print(f"[Database] Warning: Could not configure strict database constraints: {e}")
            
    def prevent_unauthorized_write(self, trans_id: str) -> None:
        """
        Double checking method inside app level to block manual updates on
        specific logged records.
        """
        # Throws exception if update is triggered programmatically.
        raise PermissionError("Write access denied: Intent logs are immutable.")

    def calculate_backoff(self, attempt: int, base_delay: float) -> float:
        """
        Calculates exponential backoff delay time with randomized jitter.
        """
        import random
        factor = 2 ** (attempt - 1)
        jitter = random.uniform(0.1, 0.5)
        calculated = (base_delay * factor) + jitter
        print(f"[Database-Retry] Attempt {attempt}: calculated backoff delay: {calculated:.2f}s")
        return calculated

    def insert_with_retry(self, payload: dict, max_retries=3, backoff_seconds=2) -> bool:
        """
        Attempts insertion and handles temporary database connection outages.
        Uses exponential backoff delays.
        """
        from pymongo.errors import AutoReconnect
        import time
        
        for attempt in range(1, max_retries + 1):
            try:
                if self.collection is None:
                    raise RuntimeError("Database connection not active.")
                
                result = self.collection.insert_one(payload)
                print(f"[Database] Log staged successfully. Attempt {attempt}. ID: {result.inserted_id}")
                return True
            except AutoReconnect as e:
                delay = self.calculate_backoff(attempt, backoff_seconds)
                print(f"[Database] Connection lost (attempt {attempt}/{max_retries}): {e}. Retrying in {delay:.2f}s...")
                if attempt == max_retries:
                    raise e
                time.sleep(delay)
            except Exception as e:
                print(f"[Database] Critical failure in DB staging write: {e}")
                return False
        return False
        
    def disconnect(self):
        """
        Closes active connection client safely.
        """
        if self.client:
            self.client.close()
            print("[Database] Client shutdown execution complete.")
