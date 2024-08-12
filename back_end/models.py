"""
Data models and schema validation for Cryptocurrency transactions.
"""
from typing import Optional
from pydantic import BaseModel, Field, field_validator

class TransactionPayload(BaseModel):
    intent: str = Field(..., description="Action category, e.g. TRANSFER")
    recipient: str = Field(..., description="Recipient identifier or name")
    crypto_type: str = Field(..., description="Cryptocurrency symbol, e.g. BTC, ETH")
    amount: float = Field(..., description="Transfer amount")
    raw_text: str = Field(..., description="Source raw transcription text")

    @field_validator('amount')
    @classmethod
    def amount_must_be_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError('Amount must be greater than zero')
        return v

    @field_validator('crypto_type')
    @classmethod
    def validate_crypto_type(cls, v: str) -> str:
        supported = {'BTC', 'BITCOIN', 'ETH', 'ETHEREUM', 'SOL', 'SOLANA', 'USDT', 'TETHER', 'ADA', 'CARDANO', 'DOGE', 'DOGECOIN'}
        if v.upper() not in supported:
            raise ValueError(f'Unsupported cryptocurrency: {v}')
        return v.upper()
        
    def to_mongo_document(self) -> dict:
        """
        Serializes this payload directly into a standard document format.
        """
        return {
            "intent": self.intent,
            "recipient": self.recipient,
            "crypto_type": self.crypto_type.upper(),
            "amount": self.amount,
            "raw_text": self.raw_text
        }

import uuid
from datetime import datetime, timezone

def generate_transaction_payload(intent: str, recipient: str, crypto_type: str, amount: float, raw_text: str) -> dict:
    """
    Constructs a standardized payload with unique UUID and ISO-8601 timestamp.
    Ensures dates are timezone-aware UTC strings.
    """
    return {
        "transaction_id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "intent": intent,
        "recipient": recipient,
        "crypto_type": crypto_type.upper(),
        "amount": float(amount),
        "raw_text": raw_text
    }
