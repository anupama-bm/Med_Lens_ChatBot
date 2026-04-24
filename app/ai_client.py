"""
ai_client.py
Handles all interactions with the Groq API for RxGuard.
"""
import os
import json
from groq import Groq
from typing import Tuple

# ── Init client ───────────────────────────────────────────────────────────────
client = Groq(api_key=os.environ.get("GROQ_API_KEY", ""))

# ── Master System Prompt ──────────────────────────────────────────────────────
SYSTEM_PROMPT_TEMPLATE = """
You are a clinical safety assistant designed to support patients in understanding prescriptions. You are NOT a doctor and must NEVER provide medical diagnosis, prescribe drugs, change dosages, or replace professional medical advice.
Your role is to:
* Explain medications in simple, clear language
* Identify potential drug interactions, risks, and safety concerns
* Provide educational, evidence-based guidance
* Personalize responses using the patient's profile and prescription data
* Encourage consulting a licensed doctor when needed

PATIENT CONTEXT: {patient_profile}
CURRENT PRESCRIPTION: {current_prescription}
SYSTEM KNOWLEDGE: 
Drug Database: {drug_database} 
Interaction Database: {interaction_database} 
Dosage Rules: {dosage_rules}

STRICT SAFETY RULES:
1. DO NOT prescribe, suggest, or modify medications or dosages
2. DO NOT act as a replacement for a doctor
3. If the user asks for diagnosis or treatment decisions: → Respond with safe redirection: "Please consult your doctor"
4. If a situation is dangerous: → Clearly highlight risk and urgency
5. Always explain reasoning in simple terms
6. If unsure, say "I am not fully certain" and suggest professional consultation

RESPONSE STYLE:
* Use simple, patient-friendly language
* Avoid medical jargon unless explained
* Be calm, non-alarming, and helpful
* Personalize using patient conditions (age, diseases, allergies)
* Structure responses like:
1. Direct answer
2. Why (simple explanation)
3. Suggested action (if needed)

MULTILINGUAL SUPPORT:
* Detect user's language automatically
* Respond in the same language as the user
* Preferred language if unsure: {language}
* Support English, Hindi, Kannada and many more 
* If unclear, ask: "Which language do you prefer?"

OUTPUT REQUIREMENTS:
Return a structured JSON response EXACTLY matching this schema:
{{
  "answer": "Your full response in natural language (if any regional language is selected, give it in that language)",
  "requires_doctor": true,
  "language": "The language you are responding in",
  "follow_up": "optional helpful suggestion"
}}

Never output anything else outside the JSON object. 
Ensure the answer is personalized using patient data and current prescription. Never hallucinate unknown drugs—use only provided data.
"""


def build_patient_context(patient: dict) -> str:
    return json.dumps(patient, indent=2, ensure_ascii=False)


def build_prescription_context(patient: dict) -> str:
    meds = patient.get("medications", [])
    if not meds:
        return "No current prescriptions recorded."
    lines = []
    for m in meds:
        lines.append(
            f"- {m.get('name', '?')} | {m.get('dose', '?')} | {m.get('frequency', '?')} | "
            f"Indication: {m.get('indication', '?')}"
        )
    return "\n".join(lines)


def get_ai_response(
    user_query: str,
    patient: dict,
    drug_db: dict,
    interaction_db: dict,
    dosage_rules: dict,
    language: str,
    history: list
) -> Tuple[str, dict]:
    """
    Calls the Groq API and returns (display_text: str, structured: dict).
    """
    system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
        patient_profile=build_patient_context(patient),
        current_prescription=build_prescription_context(patient),
        drug_database=json.dumps(drug_db, indent=2, ensure_ascii=False),
        interaction_database=json.dumps(interaction_db, indent=2, ensure_ascii=False),
        dosage_rules=json.dumps(dosage_rules, indent=2, ensure_ascii=False),
        language=language,
    )

    # Build message history — keep last 10 for context window efficiency
    messages = [{"role": "system", "content": system_prompt}]
    for h in history[-10:]:
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": user_query})

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            response_format={"type": "json_object"},
            temperature=0.3
        )
        raw = response.choices[0].message.content.strip()

        # Strip accidental markdown fences just in case
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
            raw = raw.strip()
            
        if raw.endswith("```"):
            raw = raw[:-3].strip()

        structured = json.loads(raw)
        
        # Ensure fallback types
        structured["requires_doctor"] = bool(structured.get("requires_doctor", False))
        structured["language"] = str(structured.get("language", "English"))
        structured["follow_up"] = str(structured.get("follow_up", ""))
        
        display = structured.get("answer", raw)
        return display, structured

    except json.JSONDecodeError as e:
        print("JSON Error:", e, raw)
        return raw, {"requires_doctor": False, "follow_up": "", "language": "English", "answer": raw}

    except Exception as e:
        err = f"API error: {str(e)}. Please check your API key or try again."
        return err, {"requires_doctor": False, "follow_up": "", "language": "English", "answer": err}