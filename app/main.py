"""
main.py
RxGuard – Clinical Safety Assistant
FastAPI backend with full Swagger UI support.
"""
import os
from typing import List, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# ── Load env ──────────────────────────────────────────────────────────────────
load_dotenv()

# ── Local imports (must resolve correctly) ────────────────────────────────────
# try:
#     from app.models import (
#         ChatRequest, ChatResponse,
#         DrugInfo, DrugListResponse,
#         InteractionInfo, InteractionCheckRequest,
#         HealthResponse, PatientProfile
#     )
#     from app.claude_client import get_claude_response
#     from app.drug_db import DRUG_DATABASE, INTERACTION_DATABASE, DOSAGE_RULES
# except ImportError as e:
#     raise ImportError(f"❌ Import failed: {e}. Make sure 'app/' is a package and PYTHONPATH is correct.")
from app.models import (
    ChatRequest, ChatResponse,
    DrugInfo, DrugListResponse,
    InteractionInfo, InteractionCheckRequest,
    HealthResponse, PatientProfile
)

from app.ai_client import get_ai_response
from app.drug_db import DRUG_DATABASE, INTERACTION_DATABASE, DOSAGE_RULES



# ── FastAPI app ───────────────────────────────────────────────────────────────
app = FastAPI(
    title="RxGuard – Clinical Safety Assistant API",
    description="""
## 💊 RxGuard API

**RxGuard** is a clinical safety assistant that helps patients understand their prescriptions 
using AI-powered analysis backed by a curated drug knowledge base.

### Features
- 🤖 **AI Chat** — Ask medication questions in natural language (multi-language support)
- 💊 **Drug Lookup** — Get details on any drug in the database
- ⚠️ **Interaction Checker** — Check for drug-drug interactions
- 👤 **Patient-aware** — Personalized responses based on patient profile and current medications

### Supported Languages
English, Hindi (हिन्दी), Kannada (ಕನ್ನಡ), Tamil (தமிழ்), Telugu (తెలుగు), Marathi (मराठी)

### ⚠️ Disclaimer
RxGuard is an **educational tool only**. It does **not** replace a licensed physician. 
Always consult your doctor for medical decisions.
    """,
    version="1.0.0",
    contact={"name": "RxGuard Support"},
    license_info={"name": "Educational Use Only"},
    openapi_tags=[
        {"name": "Chat", "description": "AI-powered medication Q&A"},
        {"name": "Drugs", "description": "Drug database lookup and information"},
        {"name": "Interactions", "description": "Drug-drug interaction checker"},
        {"name": "Patient", "description": "Default patient profile helpers"},
        {"name": "Health", "description": "Service health and status"},
    ]
)

# ── CORS ──────────────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─────────────────────────────────────────────────────────────────────────────
# HEALTH
# ─────────────────────────────────────────────────────────────────────────────
@app.get("/health", response_model=HealthResponse, tags=["Health"])
def health_check():
    return HealthResponse(
        status="ok",
        service="RxGuard Clinical Safety Assistant",
        version="1.0.0"
    )

# ─────────────────────────────────────────────────────────────────────────────
# CHAT
# ─────────────────────────────────────────────────────────────────────────────
@app.post("/chat", response_model=ChatResponse, tags=["Chat"])
def chat(request: ChatRequest):
    if not os.environ.get("GROQ_API_KEY"):
        raise HTTPException(
            status_code=503,
            detail="GROQ_API_KEY is not configured."
        )

    patient_dict = request.patient.model_dump()
    patient_dict["medications"] = [m.model_dump() for m in request.patient.medications]

    history_dicts = [{"role": h.role, "content": h.content} for h in request.history]

    answer_text, structured = get_ai_response(
        user_query=request.query,
        patient=patient_dict,
        drug_db=DRUG_DATABASE,
        interaction_db=INTERACTION_DATABASE,
        dosage_rules=DOSAGE_RULES,
        language=request.language,
        history=history_dicts,
    )

    return ChatResponse(
        answer=structured.get("answer", answer_text),
        requires_doctor=structured.get("requires_doctor", False),
        language=structured.get("language", "English"),
        follow_up=structured.get("follow_up", ""),
    )

# ─────────────────────────────────────────────────────────────────────────────
# DRUGS
# ─────────────────────────────────────────────────────────────────────────────
@app.get("/drugs", response_model=DrugListResponse, tags=["Drugs"])
def list_drugs():
    drugs = sorted(DRUG_DATABASE.keys())
    return DrugListResponse(drugs=drugs, total=len(drugs))


@app.get("/drugs/{drug_name}", response_model=DrugInfo, tags=["Drugs"])
def get_drug(drug_name: str):
    key = drug_name.lower().strip()
    drug = DRUG_DATABASE.get(key)
    if not drug:
        raise HTTPException(status_code=404, detail=f"Drug '{drug_name}' not found.")
    return DrugInfo(
        drug_name=key,
        drug_class=drug["class"],
        common_uses=drug["common_uses"],
        common_side_effects=drug["common_side_effects"],
        take_with_food=drug["take_with_food"],
        renal_caution=drug["renal_caution"],
        notes=drug["notes"],
    )

# ─────────────────────────────────────────────────────────────────────────────
# INTERACTIONS
# ─────────────────────────────────────────────────────────────────────────────
@app.get("/interactions", response_model=List[InteractionInfo], tags=["Interactions"])
def list_interactions():
    severity_order = {"HIGH": 0, "MODERATE": 1, "LOW": 2}
    results = [
        InteractionInfo(
            drug_a=pair.split("+")[0],
            drug_b=pair.split("+")[1],
            severity=info["severity"],
            effect=info["effect"],
            recommendation=info["recommendation"],
        )
        for pair, info in INTERACTION_DATABASE.items()
    ]
    return sorted(results, key=lambda x: severity_order.get(x.severity, 99))


@app.post("/interactions/check", response_model=Optional[InteractionInfo], tags=["Interactions"])
def check_interaction(request: InteractionCheckRequest):
    a = request.drug_a.lower().strip()
    b = request.drug_b.lower().strip()

    info = (
        INTERACTION_DATABASE.get(f"{a}+{b}") or
        INTERACTION_DATABASE.get(f"{b}+{a}")
    )

    if not info:
        return None

    return InteractionInfo(
        drug_a=a,
        drug_b=b,
        severity=info["severity"],
        effect=info["effect"],
        recommendation=info["recommendation"],
    )


@app.get("/interactions/{drug_name}", response_model=List[InteractionInfo], tags=["Interactions"])
def get_drug_interactions(drug_name: str):
    key = drug_name.lower().strip()
    results = [
        InteractionInfo(
            drug_a=a,
            drug_b=b,
            severity=info["severity"],
            effect=info["effect"],
            recommendation=info["recommendation"],
        )
        for pair, info in INTERACTION_DATABASE.items()
        for a, b in [pair.split("+")]
        if key in (a, b)
    ]

    if not results and key not in DRUG_DATABASE:
        raise HTTPException(status_code=404, detail=f"Drug '{drug_name}' not found.")

    return results


@app.get("/patient/default", response_model=PatientProfile, tags=["Patient"])
def get_default_patient():
    return PatientProfile()

@app.get("/dosage-rules", tags=["Drugs"])
def get_dosage_rules():
    return DOSAGE_RULES


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", reload=True)

    # uvicorn app.main:app --reload