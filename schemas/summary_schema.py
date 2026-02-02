from pydantic import BaseModel
from typing import List

class Summary(BaseModel):
    tldr: str
    key_points: List[str]
    entities: List[str]
    claims: List[str]
    risks: List[str]

class AgentResponse(BaseModel):
    status: str
    source_url: str
    title: str
    summary: Summary
