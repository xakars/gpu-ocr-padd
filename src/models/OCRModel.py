
from pydantic import BaseModel


class OCRModel(BaseModel):
    coordinate: list
    result: set


class Base64PostModel(BaseModel):
    base64_str: str  # base64
