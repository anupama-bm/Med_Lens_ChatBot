"""
models.py
Pydantic request/response models for RxGuard FastAPI.
"""
from typing import List, Optional
from pydantic import BaseModel, Field


# ── Medication ────────────────────────────────────────────────────────────────

class Medication(BaseModel):
    name: str = Field(..., example="Metformin")
    dose: str = Field(..., example="500mg")
    frequency: str = Field(..., example="Twice daily")
    indication: str = Field(..., example="Type 2 Diabetes")


# ── Patient Profile ───────────────────────────────────────────────────────────

class PatientProfile(BaseModel):
    name: str = Field(default="Demo Patient", example="Demo Patient")
    age: int = Field(default=58, ge=1, le=120, example=58)
    gender: str = Field(default="Male", example="Male")
    weight_kg: float = Field(default=72.0, gt=0, le=300, example=72.0)
    conditions: List[str] = Field(
        default=["Type 2 Diabetes", "Hypertension"],
        example=["Type 2 Diabetes", "Hypertension"]
    )
    allergies: List[str] = Field(
        default=["Penicillin"],
        example=["Penicillin"]
    )
    medications: List[Medication] = Field(
        default=[
            Medication(name="Metformin", dose="500mg", frequency="Twice daily", indication="Type 2 Diabetes"),
            Medication(name="Amlodipine", dose="5mg", frequency="Once daily", indication="Hypertension"),
            Medication(name="Atorvastatin", dose="10mg", frequency="Once at night", indication="High Cholesterol"),
        ]
    )
    renal_impairment: bool = Field(default=False, example=False)
    pregnant: bool = Field(default=False, example=False)
    notes: str = Field(default="", example="")


# ── Chat History ──────────────────────────────────────────────────────────────

class ChatMessage(BaseModel):
    role: str = Field(..., example="user", description="'user' or 'assistant'")
    content: str = Field(..., example="What are the side effects of Metformin?")


# ── Chat Request ──────────────────────────────────────────────────────────────

class ChatRequest(BaseModel):
    query: str = Field(
        ...,
        example="Can I take ibuprofen with my current medications?",
        description="The user's question about their medication or health"
    )
    patient: PatientProfile = Field(
        default_factory=PatientProfile,
        description="Current patient profile with demographics and medications"
    )
    language: str = Field(
        default="Auto-detect",
        example="English",
        description="Preferred response language. Options: Auto-detect, English, Hindi, Kannada, Tamil, Telugu, Marathi"
    )
    history: List[ChatMessage] = Field(
        default=[],
        description="Previous conversation messages (up to 10 used for context)"
    )


# ── Chat Response ─────────────────────────────────────────────────────────────

class ChatResponse(BaseModel):
    answer: str = Field(..., description="Patient-friendly response from RxGuard")
    requires_doctor: bool = Field(..., description="True if the query warrants professional medical consultation")
    language: str = Field(..., description="Language the response was given in")
    follow_up: str = Field(default="", description="Optional helpful tip or next step for the patient")


# ── Drug Info ─────────────────────────────────────────────────────────────────

class DrugInfo(BaseModel):
    drug_name: str
    drug_class: str
    common_uses: List[str]
    common_side_effects: List[str]
    take_with_food: bool
    renal_caution: bool
    notes: str


# ── Interaction Info ──────────────────────────────────────────────────────────

class InteractionInfo(BaseModel):
    drug_a: str
    drug_b: str
    severity: str
    effect: str
    recommendation: str


class InteractionCheckRequest(BaseModel):
    drug_a: str = Field(..., example="warfarin")
    drug_b: str = Field(..., example="aspirin")


# ── Drug List Response ────────────────────────────────────────────────────────

class DrugListResponse(BaseModel):
    drugs: List[str]
    total: int


# ── Health Check ──────────────────────────────────────────────────────────────

class HealthResponse(BaseModel):
    status: str
    service: str
    version: str