from fastapi import APIRouter

from backend.schemas import Student
from backend.predictor import predict

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "Welcome to HireWise AI 🚀"
    }


@router.post("/predict")
def placement_prediction(student: Student):

    result = predict(student.model_dump())

    return result