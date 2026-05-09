from pydantic import BaseModel

class PlannerResponse(BaseModel):

    strategy: str
    needs_web_search: bool
    reasoning: str

