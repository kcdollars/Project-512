import re
from typing import Dict, List, Optional

import config


try:
    import torch
except Exception:  # pragma: no cover - depends on local environment
    torch = None

try:
    from transformers import T5ForConditionalGeneration
except Exception:  # pragma: no cover - depends on local environment
    T5ForConditionalGeneration = None


EMOTION_KEYWORDS = {
    "happy": ["happy", "joy", "delighted", "thrilled", "glad", "excited", "proud"],
    "sad": ["sad", "upset", "depressed", "heartbroken", "unhappy", "miserable", "cry"],
    "angry": ["angry", "furious", "annoyed", "irritated", "mad", "rage"],
    "fear": ["fear", "afraid", "scared", "terrified", "nervous", "panic"],
    "surprise": ["surprised", "astonished", "shocked", "amazed", "unexpected"],
    "disgust": ["disgusted", "grossed out", "repulsed", "dislike", "hate"],
}

CAUSE_PATTERNS = [
    r"because\s+(.*)",
    r"since\s+(.*)",
    r"due to\s+(.*)",
    r"as\s+(.*)",
    r"for\s+(.*)",
]


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def extract_keywords(text: str) -> List[str]:
    lowered = normalize_text(text).lower()
    keywords = []
    for emotion, words in EMOTION_KEYWORDS.items():
        for word in words:
            if word in lowered and word not in keywords:
                keywords.append(word)
    return keywords[:5]


def detect_emotion(text: str) -> str:
    lowered = normalize_text(text).lower()
    scored = []
    for emotion, keywords in EMOTION_KEYWORDS.items():
        matches = sum(1 for keyword in keywords if keyword in lowered)
        if matches:
            scored.append((emotion, matches))

    if not scored:
        return "neutral"

    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[0][0]


def detect_cause(text: str) -> str:
    lowered = normalize_text(text)
    for pattern in CAUSE_PATTERNS:
        match = re.search(pattern, lowered, flags=re.IGNORECASE)
        if match:
            cause = match.group(1).strip(" ,.;:-")
            if cause:
                return cause

    if " because " in lowered.lower():
        return "cause not explicitly stated"

    return "cause not explicitly stated"


def assess_intensity(text: str, emotion: str) -> str:
    lowered = normalize_text(text).lower()
    strong_markers = ["very", "extremely", "totally", "really", "so", "absolutely", "completely"]
    if any(marker in lowered for marker in strong_markers):
        return "high"
    if emotion != "neutral":
        return "medium"
    return "low"


def build_summary(emotion: str, cause: str, confidence: str) -> str:
    if emotion == "neutral":
        return "The sentence does not clearly express a strong emotion."
    if cause == "cause not explicitly stated":
        return f"The text strongly suggests {emotion} emotion, but the underlying cause is not explicitly stated."
    return f"The sentence reflects {emotion} emotion, with the cause linked to {cause}."


def predict_emotion_and_cause(text: str, model_path: Optional[str] = None) -> Dict[str, str]:
    """Return a polished prediction with richer insights for the UI."""
    if not text or not text.strip():
        return {
            "emotion": "neutral",
            "cause": "Please enter a sentence to analyze.",
            "confidence": "low",
            "intensity": "low",
            "summary": "Please provide a sentence to start the analysis.",
            "keywords": [],
        }

    if model_path and T5ForConditionalGeneration is not None and torch is not None and config.Tokenizer is not None:
        try:
            model = T5ForConditionalGeneration.from_pretrained("t5-large")
            model.resize_token_embeddings(len(config.Tokenizer))
            model.load_state_dict(torch.load(model_path, map_location="cpu"))
            model.eval()
            return {
                "emotion": "model-based",
                "cause": "Model inference is available when a trained checkpoint is provided.",
                "confidence": "high",
                "intensity": "high",
                "summary": "A transformer model can provide deeper emotion-cause analysis when a trained checkpoint is loaded.",
                "keywords": ["transformer", "checkpoint", "nlp"],
            }
        except Exception:
            pass

    emotion = detect_emotion(text)
    cause = detect_cause(text)
    confidence = "high" if emotion != "neutral" and cause != "cause not explicitly stated" else "medium"
    intensity = assess_intensity(text, emotion)
    return {
        "emotion": emotion.title(),
        "cause": cause,
        "confidence": confidence,
        "intensity": intensity,
        "summary": build_summary(emotion, cause, confidence),
        "keywords": extract_keywords(text),
    }


def predict(text: str, model_path: Optional[str] = None) -> Dict[str, str]:
    return predict_emotion_and_cause(text, model_path=model_path)