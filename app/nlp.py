"""Extraction des caractéristiques d'un logement avec Qwen (Ollama) puis validation Pydantic."""

import json
import os

import requests

from app.schemas import HouseFeatures

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

PROMPT = """Tu extrais les caractéristiques d'un logement à partir d'une description.
Réponds uniquement avec un objet JSON contenant exactement ces clés :
area_m2 (nombre), bedrooms (entier), bathrooms (entier), age_years (nombre),
distance_center_km (nombre), neighborhood (texte).
Le quartier doit être l'un de : Centre, Maarif, Sidi Maarouf, Ain Sebaa.
Si une information n'est pas dans la description, mets null. N'invente rien."""


def extract_raw_features(message: str) -> str:
    """Envoie la description à Qwen et renvoie sa réponse brute (texte JSON)."""
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "messages": [
                {"role": "system", "content": PROMPT},
                {"role": "user", "content": message},
            ],
            "format": "json",
            "stream": False,
            "options": {"temperature": 0},
        },
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]


def extract_features(message: str) -> HouseFeatures:
    """Description -> HouseFeatures validé (lève ValidationError si la réponse est invalide)."""
    return HouseFeatures.model_validate_json(extract_raw_features(message))


if __name__ == "__main__":
    exemple = (
        "Je cherche une maison à Maarif de 120 m2, 3 chambres, 2 salles de bain, "
        "construite il y a 10 ans, à 5,5 km du centre."
    )
    print(json.dumps(extract_features(exemple).model_dump(), indent=2, ensure_ascii=False))
