from pydantic import BaseModel

class Problem(BaseModel):
    category: str
    description: str
    latitude: float
    longitude: float