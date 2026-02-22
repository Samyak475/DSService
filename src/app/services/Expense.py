from typing import Optional
from langchain_mistralai import ChatMistralAI
from pydantic import BaseModel, Field

class Expense(BaseModel):
    """Information about a transaction made on any bank card."""
    amount: Optional[str] = Field(default=None, description="The exact monetary amount spent in the transaction")
    merchant: Optional[str] = Field(default=None, description="The merchant, shop, or entity name where the transaction was made")
    currency: Optional[str] = Field(default=None, description="The currency of the transaction, such as INR, USD, etc.")