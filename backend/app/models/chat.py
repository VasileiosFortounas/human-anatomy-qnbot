# backend/app/models/chat.py
from pydantic import BaseModel

class Question(BaseModel):
    """
    Data structure for the incoming user query.
    """
    user_input: str

class Answer(BaseModel):
    """
    Data structure for the outgoing LLM response.
    """
    response_text: str