
from pydantic import BaseModel, Field, ConfigDict


class AskRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    query: str = Field(min_length=1, max_length=2000)
    top_k: int = Field(default=5, ge=1, le=20)


class Source(BaseModel):
    reference: str
    name: str
    source_file: str
    similarity: float


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]
