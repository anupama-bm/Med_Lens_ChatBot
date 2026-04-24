"""
drug_db.py
Embedded drug knowledge base for RxGuard.
"""

DRUG_DATABASE = {
    "metformin": {
        "class": "Biguanide (antidiabetic)",
        "common_uses": ["Type 2 diabetes"],
        "common_side_effects": ["Nausea", "Diarrhea", "Stomach upset", "Lactic acidosis (rare)"],
        "take_with_food": True,
        "renal_caution": True,
        "notes": "Stop before contrast dye procedures. Do not crush XR tablets."
    },
    "amlodipine": {
        "class": "Calcium channel blocker (antihypertensive)",
        "common_uses": ["Hypertension", "Angina"],
        "common_side_effects": ["Ankle swelling", "Flushing", "Headache", "Dizziness"],
        "take_with_food": False,
        "renal_caution": False,
        "notes": "Grapefruit juice may increase drug levels — avoid."
    },
    "atorvastatin": {
        "class": "Statin (cholesterol-lowering)",
        "common_uses": ["High cholesterol", "Cardiovascular risk reduction"],
        "common_side_effects": ["Muscle pain (myopathy)", "Liver enzyme elevation", "Headache"],
        "take_with_food": False,
        "renal_caution": False,
        "notes": "Report unexplained muscle pain immediately. Avoid grapefruit."
    },
    "aspirin": {
        "class": "NSAID / Antiplatelet",
        "common_uses": ["Pain relief", "Fever", "Heart attack/stroke prevention"],
        "common_side_effects": ["Stomach irritation", "Bleeding risk", "Tinnitus at high doses"],
        "take_with_food": True,
        "renal_caution": True,
        "notes": "Low-dose (75mg) for cardiac use; do not stop without doctor advice."
    },
    "warfarin": {
        "class": "Anticoagulant (blood thinner)",
        "common_uses": ["Atrial fibrillation", "DVT", "PE prevention"],
        "common_side_effects": ["Bleeding (gums, urine, stools)", "Bruising"],
        "take_with_food": False,
        "renal_caution": True,
        "notes": "Requires regular INR monitoring. Many food/drug interactions — consistent Vitamin K intake important."
    },
    "omeprazole": {
        "class": "Proton pump inhibitor (PPI)",
        "common_uses": ["Acid reflux (GERD)", "Peptic ulcer", "Stomach protection with NSAIDs"],
        "common_side_effects": ["Headache", "Diarrhea", "Nausea", "Low magnesium (long-term)"],
        "take_with_food": False,
        "renal_caution": False,
        "notes": "Take 30 min before meals for best effect. Long-term use may affect B12 absorption."
    },
    "lisinopril": {
        "class": "ACE inhibitor (antihypertensive)",
        "common_uses": ["Hypertension", "Heart failure", "Diabetic nephropathy"],
        "common_side_effects": ["Dry cough", "Dizziness", "High potassium", "Angioedema (rare, serious)"],
        "take_with_food": False,
        "renal_caution": True,
        "notes": "Stop immediately and seek help if lip/tongue swelling (angioedema). Avoid potassium supplements."
    },
    "paracetamol": {
        "class": "Analgesic / Antipyretic",
        "common_uses": ["Pain", "Fever"],
        "common_side_effects": ["Liver damage at overdose"],
        "take_with_food": False,
        "renal_caution": False,
        "notes": "Max 4g/day in adults; lower limit with alcohol use or liver disease. Safest OTC pain reliever for most."
    },
    "ibuprofen": {
        "class": "NSAID (anti-inflammatory)",
        "common_uses": ["Pain", "Inflammation", "Fever"],
        "common_side_effects": ["Stomach ulcer", "Kidney strain", "Increased blood pressure", "Fluid retention"],
        "take_with_food": True,
        "renal_caution": True,
        "notes": "Avoid in patients with kidney disease, heart failure, or active ulcers."
    },
    "amoxicillin": {
        "class": "Penicillin antibiotic",
        "common_uses": ["Bacterial infections (throat, ear, chest, UTI)"],
        "common_side_effects": ["Nausea", "Diarrhea", "Rash", "Allergic reaction"],
        "take_with_food": False,
        "renal_caution": False,
        "notes": "Complete the full course even if feeling better. Allergic cross-reaction with penicillin-class."
    },
    "levothyroxine": {
        "class": "Thyroid hormone replacement",
        "common_uses": ["Hypothyroidism"],
        "common_side_effects": ["Palpitations if overdosed", "Weight changes", "Insomnia"],
        "take_with_food": False,
        "renal_caution": False,
        "notes": "Take on empty stomach, 30–60 min before breakfast. Many drugs interfere — take separately."
    },
    "glibenclamide": {
        "class": "Sulfonylurea (antidiabetic)",
        "common_uses": ["Type 2 diabetes"],
        "common_side_effects": ["Hypoglycemia (low blood sugar)", "Weight gain", "Nausea"],
        "take_with_food": True,
        "renal_caution": True,
        "notes": "High hypoglycemia risk, especially in elderly and renal impaired. Monitor blood sugar."
    },
    "rosuvastatin": {
        "class": "Statin (cholesterol-lowering)",
        "common_uses": ["High cholesterol", "Cardiovascular risk"],
        "common_side_effects": ["Muscle pain", "Headache", "Liver enzyme rise"],
        "take_with_food": False,
        "renal_caution": True,
        "notes": "Lower doses in Asian patients; renal dose adjustment needed."
    }
}

INTERACTION_DATABASE = {
    "warfarin+aspirin": {
        "severity": "HIGH",
        "effect": "Both thin the blood. Combined use dramatically increases bleeding risk.",
        "recommendation": "Only use together under strict medical supervision with frequent INR monitoring."
    },
    "warfarin+ibuprofen": {
        "severity": "HIGH",
        "effect": "Ibuprofen displaces warfarin from proteins, raising warfarin levels and bleeding risk.",
        "recommendation": "Avoid. Use paracetamol for pain instead, and inform your doctor."
    },
    "metformin+ibuprofen": {
        "severity": "MODERATE",
        "effect": "NSAIDs like ibuprofen can reduce kidney function, leading to metformin accumulation and lactic acidosis risk.",
        "recommendation": "Prefer paracetamol for pain. If NSAID needed, use shortest duration and monitor kidney function."
    },
    "lisinopril+ibuprofen": {
        "severity": "MODERATE",
        "effect": "NSAIDs reduce the blood pressure-lowering effect of lisinopril and can impair kidney function.",
        "recommendation": "Avoid regular NSAID use. Use paracetamol if pain relief is needed."
    },
    "lisinopril+potassium": {
        "severity": "MODERATE",
        "effect": "ACE inhibitors like lisinopril raise potassium. Adding potassium supplements can cause dangerous hyperkalemia.",
        "recommendation": "Do not self-add potassium supplements. Inform doctor of any supplements taken."
    },
    "atorvastatin+amlodipine": {
        "severity": "LOW",
        "effect": "Amlodipine can slightly increase atorvastatin levels, mildly raising myopathy risk.",
        "recommendation": "Generally safe together. Report any unexplained muscle pain to your doctor."
    },
    "glibenclamide+aspirin": {
        "severity": "MODERATE",
        "effect": "Aspirin can enhance the blood-sugar-lowering effect of glibenclamide, increasing hypoglycemia risk.",
        "recommendation": "Monitor blood sugar more closely. Watch for dizziness, sweating, confusion."
    },
    "levothyroxine+omeprazole": {
        "severity": "LOW",
        "effect": "PPIs may reduce absorption of levothyroxine, decreasing its effectiveness.",
        "recommendation": "Take levothyroxine at least 4 hours apart from omeprazole. Inform your doctor."
    },
    "metformin+glibenclamide": {
        "severity": "LOW",
        "effect": "Common combination for diabetes. Low-level hypoglycemia risk from glibenclamide still applies.",
        "recommendation": "Standard combination — monitor blood sugar as advised by your doctor."
    }
}

DOSAGE_RULES = {
    "elderly_caution": [
        "glibenclamide", "warfarin", "ibuprofen", "amoxicillin"
    ],
    "renal_impairment_caution": [
        "metformin", "lisinopril", "glibenclamide", "ibuprofen", "rosuvastatin", "warfarin"
    ],
    "pregnancy_avoid": [
        "warfarin", "ibuprofen", "lisinopril", "atorvastatin", "rosuvastatin"
    ],
    "take_with_food": [
        "metformin", "aspirin", "ibuprofen", "glibenclamide"
    ],
    "take_on_empty_stomach": [
        "levothyroxine", "omeprazole"
    ],
    "max_daily_doses": {
        "paracetamol": "4000mg (adults); 2000mg if liver disease or alcohol use",
        "ibuprofen": "1200mg OTC; 2400mg prescription max",
        "aspirin_cardiac": "75-100mg/day",
        "omeprazole": "20-40mg/day"
    },
    "general_rules": [
        "Never stop a prescription medication abruptly without consulting your doctor.",
        "Always complete antibiotic courses fully.",
        "Report any new or unusual symptoms to your doctor promptly.",
        "Avoid alcohol with most medications unless specifically cleared by your doctor."
    ]
}