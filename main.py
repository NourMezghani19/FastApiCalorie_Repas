from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from calories_service import calculer_calories
from meal_plan_service import generer_plan
from meal_analyzer import analyser_repas, load_model

app = FastAPI(title="Nutrition IA API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Charger le modèle au démarrage
@app.on_event("startup")
async def startup():
    load_model()

# ── Modèles Pydantic ─────────────────────────────────────────────────────────

class ProfilRequest(BaseModel):
    poids_kg: float
    taille_cm: float
    age: int
    sexe: str
    activite: str

class PlanRequest(BaseModel):
    calories_cible: int
    objectif: str
    allergies: Optional[List[str]] = []

# ── Endpoints ────────────────────────────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "Nutrition IA API opérationnelle ✓"}

@app.post("/api/calories")
def get_calories(profil: ProfilRequest):
    try:
        return calculer_calories(
            profil.poids_kg, profil.taille_cm,
            profil.age, profil.sexe, profil.activite
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/analyser-repas")
async def analyse_repas(file: UploadFile = File(...)):
    try:
        image_bytes = await file.read()
        return analyser_repas(image_bytes)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/plan-alimentaire")
def get_plan(req: PlanRequest):
    try:
        return generer_plan(req.calories_cible, req.objectif, req.allergies)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))