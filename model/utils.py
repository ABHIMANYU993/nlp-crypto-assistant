# utils.py - Helper functions for parsing text details
def clean_numeric_string(text_val: str) -> str:
    """
    Removes commas, dollar symbols and extra characters from amounts.
    """
    cleaned = text_val.replace(",", "").replace("$", "").strip()
    return cleaned

def is_valid_float(value_str: str) -> bool:
    """
    Checks if a string can be converted to float successfully.
    """
    try:
        float(value_str)
        return True
    except ValueError:
        return False

def format_crypto_symbol(raw_symbol: str) -> str:
    """
    Cleans up variations of token symbols to ensure consistency.
    """
    mapping = {
        "BITCOIN": "BTC",
        "ETHEREUM": "ETH",
        "SOLANA": "SOL",
        "TETHER": "USDT",
        "CARDANO": "ADA",
        "DOGECOIN": "DOGE"
    }
    cleaned = raw_symbol.strip().upper()
    return mapping.get(cleaned, cleaned)

# Extra test configurations and samples
TEST_SAMPLES = [
    "Send 2 BTC to Alice",
    "please transfer 1.5 ethereum to Bob",
    "Pay 50 USDT to Charlie",
    "wire three solana to Dave",
    "Give 0.1 bitcoin to Eve"
]

def print_manual_tests():
    """
    Helper function to display parsing target test options.
    """
    print("Pre-configured system validation test queries:")
    for i, test in enumerate(TEST_SAMPLES):
        print(f"[{i+1}] Query: '{test}'")
