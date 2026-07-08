from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator

from api import config
from api.predict import predict_price


class PropertyData(BaseModel):
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    bedrooms: Optional[int] = None
    livable_surface: Optional[int] = None
    bathrooms: Optional[int] = None
    toilets: Optional[int] = None
    floor: Optional[int] = None
    build_year: Optional[int] = None
    facades: Optional[int] = None
    garden_surface: Optional[float] = None
    terrace_surface: Optional[float] = None
    garages: Optional[int] = None
    number_of_floors: Optional[int] = None
    total_land_surface: Optional[float] = None
    nursery_nearest_walk_m: Optional[float] = None
    preschool_nearest_walk_m: Optional[float] = None
    elementary_school_nearest_walk_m: Optional[float] = None
    high_school_nearest_walk_m: Optional[float] = None
    bus_stop_nearest_walk_m: Optional[float] = None
    tram_stop_nearest_walk_m: Optional[float] = None
    train_station_nearest_walk_m: Optional[float] = None
    train_station_nearest_drive_m: Optional[float] = None
    motorway_nearest_drive_m: Optional[float] = None
    airport_nearest_drive_m: Optional[float] = None
    charging_station_nearest_drive_m: Optional[float] = None
    supermarket_nearest_walk_m: Optional[float] = None
    supermarket_count: Optional[int] = None
    car_sharing_nearest_walk_m: Optional[float] = None
    bike_sharing_nearest_walk_m: Optional[float] = None
    post_year: Optional[int] = None
    post_month: Optional[int] = None
    new_construction: Optional[bool] = None
    vat: Optional[bool] = None
    currently_leased: Optional[bool] = None
    furnished: Optional[bool] = None
    heat_pump: Optional[bool] = None
    solar_panels: Optional[bool] = None
    air_conditioning: Optional[bool] = None
    electrical_certificate: Optional[bool] = None
    garden: Optional[bool] = None
    terrace: Optional[bool] = None
    garage: Optional[bool] = None
    cellar: Optional[bool] = None
    swimming_pool: Optional[bool] = None
    elevator: Optional[bool] = None
    access_for_disabled: Optional[bool] = None
    entry_phone: Optional[bool] = None
    attic: Optional[bool] = None
    alarm: Optional[bool] = None
    security_door: Optional[bool] = None
    rain_water_tank: Optional[bool] = None
    fireplace: Optional[bool] = None
    electric_charging_station: Optional[bool] = None
    hammam_sauna_jacuzzi: Optional[bool] = None
    domotica: Optional[bool] = None
    indoor_parking: Optional[int] = None
    outdoor_parking: Optional[int] = None
    property_type: Optional[str] = None
    province: Optional[str] = None
    region: Optional[str] = None
    heating_type: Optional[str] = None
    glazing_type: Optional[str] = None
    facade_orientation: Optional[str] = None
    terrace_orientation: Optional[str] = None
    category: Optional[str] = None
    epc: Optional[str] = None
    kitchen_equipment: Optional[str] = None
    building_state: Optional[str] = None
    postal_code: Optional[int] = None
    availability: Optional[str] = None
    flooding_area_type: Optional[str] = None

    @field_validator("category")
    @classmethod
    def supported_category(cls, value):
        if value is None:
            return value

        value = value.strip().lower()

        if value == "apartment":
            value = "appartment"

        if value in config.CATEGORIES_OUT_OF_SCOPE:
            raise ValueError(f"category '{value}' is not supported for prediction")

        return value


class PredictRequest(BaseModel):
    data: PropertyData


class PredictResponse(BaseModel):
    prediction: Optional[int] = None
    status_code: Optional[int] = None


app = FastAPI(title="ImmoEliza Price Prediction API")


@app.get("/")
def root():
    return "alive"


@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    try:
        price = predict_price(request.data.model_dump(exclude_none=True))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return PredictResponse(prediction=price, status_code=200)
