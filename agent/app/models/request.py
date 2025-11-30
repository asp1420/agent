from pydantic import BaseModel, Field
from core.conts import docs


class Ask(BaseModel):
    question: str = Field(
        description=docs.QUESTION_DESC,
        examples=[docs.QUESTION_EXAMPLE]
    )
