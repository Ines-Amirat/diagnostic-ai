from enum import Enum
from pydantic import BaseModel

class Diagnosis(str, Enum):
    INFECTION_RESPIRATOIRE = "Infection respiratoire"
    SYNDROME_CORONARIEN = "Syndrome coronarien"
    MIGRAINE = "Migraine"
    APPENDICITE = "Appendicite"
    PNEUMONIE = "Pneumonie"
    INFECTION_URINAIRE = "Infection urinaire"
    INSUFFISANCE_CARDIAQUE = "Insuffisance cardiaque"
    CRISE_D_ANGOISSE = "Crise d'angoisse"
    AVC = "Suspicion AVC"
    PYELONEPHRITE = "Pyélonéphrite"

class SymptomsInput(BaseModel):
    text: str  # description libre des symptômes
