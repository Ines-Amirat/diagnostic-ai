from fastapi import APIRouter, HTTPException
from src.api.schemas import PredictRequest, PredictResponse
from src.services.diagnostic_service import diagnose
from src.core.entities import SymptomsInput
from src.core.exceptions import InvalidInputError, ModelNotLoadedError

router = APIRouter(prefix="/diagnostic", tags=["diagnostic"])

@router.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    try:
        symptoms = SymptomsInput(text=req.text)
        label = diagnose(symptoms)
        return PredictResponse(predicted_label=label)
    except InvalidInputError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except ModelNotLoadedError as e:
        raise HTTPException(status_code=500, detail=str(e))
