# test_db.py - Basic verification for database layer
import sys
from back_end.db import DatabaseClient
from back_end.models import generate_transaction_payload

def main():
    print("Testing DB connection...")
    db = DatabaseClient()
    success = db.connect()
    if success:
        print("DB Connection test PASSED.")
        payload = generate_transaction_payload(
            intent="TRANSFER",
            recipient="Bob",
            crypto_type="ETH",
            amount=1.5,
            raw_text="transfer 1.5 ethereum to Bob"
        )
        print("Generated payload details:")
        print(f"UUID: {payload['transaction_id']}")
        print(f"ISO Timestamp: {payload['timestamp']}")
        
        # Cleanup
        db.collection.delete_many({"recipient": "Bob"})
        db.insert_transaction_intent(payload)
        
        doc = db.collection.find_one({"transaction_id": payload["transaction_id"]})
        if doc and "timestamp" in doc:
            print("Timestamp and UUID parsing validation successful.")
            
        db.collection.delete_many({"recipient": "Bob"})
    else:
        print("DB Connection test FAILED.")
        sys.exit(1)

if __name__ == "__main__":
    main()
