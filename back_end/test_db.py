# test_db.py - Basic verification for database layer
import sys
from back_end.db import DatabaseClient

def main():
    print("Testing DB connection...")
    db = DatabaseClient()
    success = db.connect()
    if success:
        print("DB Connection test PASSED.")
        payload = {
            "transaction_id": "test-transaction-id-01",
            "intent": "TRANSFER",
            "recipient": "Alice",
            "crypto_type": "BTC",
            "amount": 2.0,
            "timestamp": "2024-08-12T13:40:12Z"
        }
        # Cleanup any old test records
        db.collection.delete_many({"recipient": "Alice"})
        print("Inserting test intent...")
        db.insert_transaction_intent(payload)
        
        # Verify inserted documents
        doc = db.collection.find_one({"transaction_id": "test-transaction-id-01"})
        if doc:
            print("Document verification: SUCCESS.")
        else:
            print("Document verification: FAILED.")
            
        db.collection.delete_many({"recipient": "Alice"})
    else:
        print("DB Connection test FAILED.")
        sys.exit(1)

if __name__ == "__main__":
    main()
