# backend/app/api/v1/router.py
from fastapi import APIRouter
from backend.app.models.chat import Question, Answer
from backend.app.services.llm_service import get_qnbot_response

# Router instance for versioning the API
router = APIRouter(prefix="/v1")

@router.post("/ask_bones", response_model=Answer)
async def ask_qnbot_endpoint(question: Question):
    """
    The API endpoint that receives the user's question, uses Pydantic 
    validation, calls the LLM service, and returns the response.
    """
    # Calls the separate service function
    response_text = await get_qnbot_response(question.user_input)
    
    # Returns the structured response
    return Answer(response_text=response_text)