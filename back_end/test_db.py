# test_db.py - Basic verification for database layer
import sys
from back_end.db import DatabaseClient

def main():
    print("Testing DB connection...")
    db = DatabaseClient()
    success = db.connect()
    if success:
        print("DB Connection test PASSED.")
        print(f"Status check active: {db.is_connected()}")
    else:
        print("DB Connection test FAILED.")
        sys.exit(1)

if __name__ == "__main__":
    main()
