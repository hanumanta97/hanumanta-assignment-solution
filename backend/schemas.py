from pydantic import BaseModel
from typing import List, Dict, Optional

class ContextPiece(BaseModel):
    type: str
    text: str

class ContextResponse(BaseModel):
    context: List[ContextPiece]   # <-- change from string to list
    source_refs: List[str]
    log_id: str
    warnings: Optional[List[str]] = []
