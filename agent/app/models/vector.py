from pydantic import BaseModel, Field
from core.conts import docs


class VectorResponse(BaseModel):
    response: str = Field(
        description=docs.VECTOR_RESPONSE_DESC
    )
