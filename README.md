<div align="center">

<br/>

```
██████╗ ██╗  ██╗ ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗ 
██╔══██╗╚██╗██╔╝██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗
██████╔╝ ╚███╔╝ ██║  ███╗██║   ██║███████║██████╔╝██║  ██║
██╔══██╗ ██╔██╗ ██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║
██║  ██║██╔╝ ██╗╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝
╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ 
```

# 💊 RxGuard — Clinical Safety Assistant

**AI-powered prescription intelligence for patients. Safe. Smart. Multilingual.**

[![FastAPI](https://img.shields.io/badge/FastAPI-0.111%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Groq](https://img.shields.io/badge/Groq-LLaMA%203.3%2070B-F55036?style=for-the-badge&logo=meta&logoColor=white)](https://groq.com/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![License](https://img.shields.io/badge/License-Educational%20Use-blueviolet?style=for-the-badge)](#disclaimer)

</div>

---

## 🌟 What is RxGuard?

**RxGuard** is an intelligent clinical safety assistant that helps patients understand their prescriptions — without replacing their doctor. It uses **LLaMA 3.3 70B** (via Groq) to deliver blazing-fast, personalized medication guidance grounded in a curated drug knowledge base.

> 🏥 Built for patients. Powered by AI. Guided by safety.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🤖 **AI Chat** | Ask any medication question in plain language — get clear, personalized answers |
| 💊 **Drug Lookup** | Instant access to drug class, uses, side effects, food interactions & renal caution |
| ⚠️ **Interaction Checker** | Detect dangerous drug-drug interactions with severity ratings (`HIGH` / `MODERATE` / `LOW`) |
| 👤 **Patient-Aware** | Responses are personalized using patient demographics, conditions, allergies & current prescriptions |
| 🌐 **Multilingual** | Auto-detects and responds in English, Hindi, Kannada, Tamil, Telugu, Marathi & more |
| 📋 **Structured Responses** | Always returns clean JSON — AI answer, doctor-required flag, language, and follow-up tip |
| 🔄 **Conversation History** | Maintains up to 10-message context for natural multi-turn conversations |
| 📖 **Interactive Docs** | Full Swagger UI at `/docs` — test every endpoint in your browser |

---

## 🧠 How It Works

```
User Query
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│                    FastAPI Backend                       │
│                                                         │
│  Patient Profile ──┐                                    │
│  Drug Database ────┼──► System Prompt Builder           │
│  Interaction DB ───┘          │                         │
│  Dosage Rules ────────────────┘                         │
│                               │                         │
│                               ▼                         │
│                    ┌─────────────────┐                  │
│                    │  Groq API       │                  │
│                    │  LLaMA 3.3 70B  │                  │
│                    └────────┬────────┘                  │
│                             │                           │
│                             ▼                           │
│              Structured JSON Response                   │
│         { answer, requires_doctor, language,            │
│           follow_up }                                   │
└─────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
chatbot/
├── 📄 .env                  # 🔑 Your secret API keys (never committed)
├── 📄 .gitignore            # Ignores .env and sensitive files
├── 📄 requirements.txt      # Python dependencies
└── 📂 app/
    ├── 📄 __init__.py       # Package initializer
    ├── 📄 main.py           # FastAPI app & all route definitions
    ├── 📄 models.py         # Pydantic request/response schemas
    ├── 📄 ai_client.py      # Groq API integration & prompt engineering
    └── 📄 drug_db.py        # Curated drug database & interaction rules
```

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/rxguard.git
cd rxguard
```

### 2. Set Up a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate       # macOS / Linux
# .venv\Scripts\activate        # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Your API Key

Create a `.env` file in the project root:

```bash
touch .env
```

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> 🔑 Get your free API key at [console.groq.com](https://console.groq.com)

### 5. Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be live at **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

## 📡 API Endpoints

### 🩺 Health Check

```http
GET /health
```

Returns service status and version.

---

### 💬 AI Chat

```http
POST /chat
```

Ask medication questions with full patient context.

**Request Body:**

```json
{
  "query": "Can I take ibuprofen with my current medications?",
  "language": "Auto-detect",
  "patient": {
    "name": "Demo Patient",
    "age": 58,
    "gender": "Male",
    "weight_kg": 72.0,
    "conditions": ["Type 2 Diabetes", "Hypertension"],
    "allergies": ["Penicillin"],
    "medications": [
      {
        "name": "Metformin",
        "dose": "500mg",
        "frequency": "Twice daily",
        "indication": "Type 2 Diabetes"
      }
    ],
    "renal_impairment": false,
    "pregnant": false
  },
  "history": []
}
```

**Response:**

```json
{
  "answer": "Taking ibuprofen with Metformin requires caution...",
  "requires_doctor": true,
  "language": "English",
  "follow_up": "Please mention this to your doctor at your next visit."
}
```

---

### 💊 Drug Database

```http
GET /drugs                    # List all drugs in the database
GET /drugs/{drug_name}        # Get detailed info for a specific drug
GET /dosage-rules             # Get all dosage adjustment rules
```

**Example Drug Response:**

```json
{
  "drug_name": "metformin",
  "drug_class": "Biguanide",
  "common_uses": ["Type 2 Diabetes"],
  "common_side_effects": ["Nausea", "Diarrhea", "Lactic acidosis (rare)"],
  "take_with_food": true,
  "renal_caution": true,
  "notes": "Hold before contrast dye procedures"
}
```

---

### ⚠️ Interaction Checker

```http
GET  /interactions                        # List all known interactions
POST /interactions/check                  # Check two specific drugs
GET  /interactions/{drug_name}            # Get all interactions for a drug
```

**Check Two Drugs:**

```json
// POST /interactions/check
{
  "drug_a": "warfarin",
  "drug_b": "aspirin"
}
```

**Response:**

```json
{
  "drug_a": "warfarin",
  "drug_b": "aspirin",
  "severity": "HIGH",
  "effect": "Increased bleeding risk",
  "recommendation": "Avoid combination unless directed by physician"
}
```

---

### 👤 Patient Profile

```http
GET /patient/default          # Returns the default demo patient profile
```

---

## 🌐 Interactive Swagger UI

After starting the server, visit:

```
http://127.0.0.1:8000/docs
```

You'll get a full interactive API explorer — test every endpoint, inspect schemas, and make live requests right from your browser.

---

## 🌍 Supported Languages

RxGuard auto-detects your language and responds accordingly:

| Language | Script |
|---|---|
| English | Latin |
| Hindi | हिन्दी |
| Kannada | ಕನ್ನಡ |
| Tamil | தமிழ் |
| Telugu | తెలుగు |
| Marathi | मराठी |
| + more | Auto-detected |

---

## 🔒 Security & Privacy

- ✅ `.env` is listed in `.gitignore` — your API key is **never committed**
- ✅ Patient data is only used within the current request context — **never stored**
- ✅ CORS is enabled for flexible frontend integration
- ✅ The AI is strictly prompted to **never prescribe, diagnose, or replace medical advice**

---

## 🛡️ AI Safety Rules

RxGuard's AI operates under strict guardrails:

1. 🚫 **No diagnosis** — never suggests what's wrong with you
2. 🚫 **No prescribing** — never recommends starting or stopping a drug
3. 🚫 **No dosage changes** — never tells you to adjust your dose
4. ✅ **Always redirects** — unsafe queries are redirected to a licensed physician
5. ✅ **Flags urgency** — dangerous situations are clearly highlighted
6. ✅ **Honest uncertainty** — says "I'm not fully certain" when appropriate

---

## 📦 Dependencies

| Package | Version | Purpose |
|---|---|---|
| `fastapi` | ≥ 0.111.0 | Web framework & API routing |
| `uvicorn[standard]` | ≥ 0.30.0 | ASGI server with hot-reload |
| `groq` | ≥ 0.11.0 | Groq API client for LLaMA inference |
| `pydantic` | ≥ 2.0.0 | Data validation & serialization |
| `python-dotenv` | ≥ 1.0.0 | Environment variable management |

---

## ⚠️ Disclaimer

> **RxGuard is an educational tool only.**
>
> It does **not** replace a licensed physician, pharmacist, or healthcare professional.
> Always consult your doctor before making any medical decisions.
> Do not use this tool in medical emergencies — call emergency services immediately.

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

<div align="center">

Made with ❤️ for patient safety

**RxGuard** — *Know your meds. Stay safe.*

</div>
