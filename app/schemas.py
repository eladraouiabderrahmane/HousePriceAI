"""Schéma Pydantic des caractéristiques extraites par le LLM (atelier 8)."""

from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field

# Catégories réellement apprises par le modèle de l'atelier 7 (OneHotEncoder.categories_)
Neighborhood = Literal["Ain Sebaa", "Centre", "Maarif", "Sidi Maarouf"]


class HouseFeatures(BaseModel):
    model_config = ConfigDict(extra="forbid")

    area_m2: Optional[float] = Field(default=None, gt=0)
    bedrooms: Optional[int] = Field(default=None, ge=0)
    bathrooms: Optional[int] = Field(default=None, ge=0)
    age_years: Optional[float] = Field(default=None, ge=0)
    distance_center_km: Optional[float] = Field(default=None, ge=0)
    neighborhood: Optional[Neighborhood] = None
