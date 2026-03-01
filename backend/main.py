from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from schemas.request_schema import DisasterRequest
from services.predictor import predict_disaster
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI Disaster Prediction API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI Disaster Prediction API Running"}

@app.post("/predict")
def predict(request: DisasterRequest):
    return predict_disaster(request)