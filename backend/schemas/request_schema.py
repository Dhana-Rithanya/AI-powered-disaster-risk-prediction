from pydantic import BaseModel

class DisasterRequest(BaseModel):
    rainfall: float
    temperature: float
    humidity: float
    wind_speed: float
    disaster_type: str