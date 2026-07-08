"""
-----------------------------------------
Config file
-----------------------------------------
Central configuration for data paths, feature groups, cleaning thresholds,
and small shared utilities used across preprocessing and model training.
"""

from pathlib import Path

import numpy as np
import pandas as pd

## ===== PATHS =====
ROOT = Path(__file__).resolve().parent.parent
DATA_STATBEL_COMMUNE = ROOT / "api" / "data" / "Year_stats.xlsx"
DATA_POSTAL_NIS = ROOT / "api" / "data" / "NIS_PostalCode_map.csv"
MODEL_PATH = ROOT / "api" / "xgboost_pipeline.joblib"

## ===== RAW INPUT =====
API_INPUT_DEFAULT = {
    "latitude": None,
    "longitude": None,
    "bedrooms": None,
    "livable_surface": None,
    "bathrooms": None,
    "toilets": None,
    "floor": None,
    "build_year": None,
    "facades": None,
    "garden_surface": None,
    "terrace_surface": None,
    "garages": None,
    "number_of_floors": None,
    "total_land_surface": None,
    "nursery_nearest_walk_m": None,
    "preschool_nearest_walk_m": None,
    "elementary_school_nearest_walk_m": None,
    "high_school_nearest_walk_m": None,
    "bus_stop_nearest_walk_m": None,
    "tram_stop_nearest_walk_m": None,
    "train_station_nearest_walk_m": None,
    "train_station_nearest_drive_m": None,
    "motorway_nearest_drive_m": None,
    "airport_nearest_drive_m": None,
    "charging_station_nearest_drive_m": None,
    "supermarket_nearest_walk_m": None,
    "supermarket_count": None,
    "car_sharing_nearest_walk_m": None,
    "bike_sharing_nearest_walk_m": None,
    "post_year": None,
    "post_month": None,
    "new_construction": None,
    "vat": None,
    "currently_leased": None,
    "furnished": None,
    "heat_pump": None,
    "solar_panels": None,
    "air_conditioning": None,
    "electrical_certificate": None,
    "garden": None,
    "terrace": None,
    "garage": None,
    "cellar": None,
    "swimming_pool": None,
    "elevator": None,
    "access_for_disabled": None,
    "entry_phone": None,
    "attic": None,
    "alarm": None,
    "security_door": None,
    "rain_water_tank": None,
    "fireplace": None,
    "electric_charging_station": None,
    "hammam_sauna_jacuzzi": None,
    "domotica": None,
    "indoor_parking": None,
    "outdoor_parking": None,
    "property_type": None,
    "province": None,
    "region": None,
    "heating_type": None,
    "glazing_type": None,
    "facade_orientation": None,
    "terrace_orientation": None,
    "category": None,
    "epc": None,
    "kitchen_equipment": None,
    "building_state": None,
    "postal_code": None,
    "availability": None,
    "flooding_area_type": None,
}

## ===== FEATURES CLASSIFICATION =====
# Features passed to numeric pipeline
NUMERIC_FEATURES = [
    "latitude",
    "longitude",
    "bedrooms",
    "livable_surface",
    "bathrooms",
    "toilets",
    "floor",
    "build_year",
    "facades",
    "garden_surface",
    "terrace_surface",
    "garages",
    "number_of_floors",
    "total_land_surface",
    "nursery_nearest_walk_m",
    "preschool_nearest_walk_m",
    "elementary_school_nearest_walk_m",
    "high_school_nearest_walk_m",
    "bus_stop_nearest_walk_m",
    "tram_stop_nearest_walk_m",
    "train_station_nearest_walk_m",
    "train_station_nearest_drive_m",
    "motorway_nearest_drive_m",
    "airport_nearest_drive_m",
    "charging_station_nearest_drive_m",
    "supermarket_nearest_walk_m",
    "supermarket_count",
    "car_sharing_nearest_walk_m",
    "bike_sharing_nearest_walk_m",
    "post_year",
    "post_month",
    "statbel_commune_median",
    "statbel_transaction_count",
    "property_age",
]

# Binary features 
# Missing values are handled by the two policy lists below
BINARY_FEATURES = [
    "new_construction",
    "vat",
    "currently_leased",
    "furnished",
    "heat_pump",
    "solar_panels",
    "air_conditioning",
    "electrical_certificate",
    "garden",
    "terrace",
    "garage",
    "cellar",
    "swimming_pool",
    "elevator",
    "access_for_disabled",
    "entry_phone",
    "attic",
    "alarm",
    "security_door",
    "rain_water_tank",
    "fireplace",
    "electric_charging_station",
    "hammam_sauna_jacuzzi",
    "domotica",
    "available_immediately",
    "indoor_parking",
    "outdoor_parking",
]

# Nominal categorical features
CATEGORICAL_FEATURES = [
    "property_type",
    "province",
    "region",
    "heating_type",
    "glazing_type",
    "facade_orientation",
    "terrace_orientation",
    "flooding_area_clean",
    "category",
]

# Ordered categorical features
ORDINAL_FEATURES = {
    "epc_quality":       ["bad", "poor", "good", "excellent"],
    "kitchen_equipment": ["Not equipped", "Partially equipped", "Fully equipped", "Super equipped"],
    "building_state":    ["To restore", "To renovate", "Normal", "Fully renovated", "Excellent", "New"],
}

# Categorical features handled with target encoding
TARGET_ENCODED_FEATURES = [
    "postal_code",
]

# Categories the model was not trained on / trained data excludes
CATEGORIES_OUT_OF_SCOPE = [
    "garage",
    "investment_property",
    "land",
    "entreprise",
]

## ===== MISSING HANDLING FOR BINARY FEATURES =====
# Missing means absence
BINARY_MISSING_AS_ZERO = [
    "heat_pump",
    "solar_panels",
    "air_conditioning",
    "garden",
    "terrace",
    "garage",
    "cellar",
    "swimming_pool",
    "elevator",
    "access_for_disabled",
    "entry_phone",
    "attic",
    "alarm",
    "security_door",
    "rain_water_tank",
    "fireplace",
    "electric_charging_station",
    "hammam_sauna_jacuzzi",
    "domotica",
]

# Missing is preserved as an Unknown category
BINARY_MISSING_AS_UNKNOWN = [
    "new_construction",
    "vat",
    "currently_leased",
    "furnished",
    "electrical_certificate",
    "available_immediately",
    "indoor_parking",
    "outdoor_parking",
]

## ===== TINY UTILS =====
def format_euros(value):
    return f"{value:,.0f}"

def nan_to_object(X):
    return X.astype("object").replace({pd.NA: np.nan})

def to_str(X):
    return X.astype(str)
