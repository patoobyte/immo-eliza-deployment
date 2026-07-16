import requests
from flask import Flask, render_template, request

from frontend import front_config as config

app = Flask(__name__)

@app.get("/")
def index():
	return render_template("index.html")

@app.get("/predict")
def predict_form():
	return render_template("predict.html")

@app.post("/predict")
def predict():
	payload = build_prediction_payload(request.form)
	try: 
		response = requests.post(
		f"{config.FASTAPI_URL}/predict",
          json=payload,
          timeout=10,
	)
		response.raise_for_status()
	except requests.RequestException:
		return render_template(
			"predict.html",
            error="The prediction service is currently unavailable.",
            form=request.form,
		)
	result = response.json()
	return render_template(
            "result.html",
            prediction=result.get("prediction"),
            form=request.form,
	)
	
def build_prediction_payload(form_data):
    data = {}

    numeric_fields = {
        "latitude": float,
        "longitude": float,
        "postal_code": int,
        "bedrooms": int,
        "livable_surface": int,
        "bathrooms": int,
        "toilets": int,
        "floor": int,
        "build_year": int,
        "facades": int,
        "garden_surface": float,
        "terrace_surface": float,
        "garages": int,
        "number_of_floors": int,
        "total_land_surface": float,
        "nursery_nearest_walk_m": float,
        "preschool_nearest_walk_m": float,
        "elementary_school_nearest_walk_m": float,
        "high_school_nearest_walk_m": float,
        "bus_stop_nearest_walk_m": float,
        "tram_stop_nearest_walk_m": float,
        "train_station_nearest_walk_m": float,
        "train_station_nearest_drive_m": float,
        "motorway_nearest_drive_m": float,
        "airport_nearest_drive_m": float,
        "charging_station_nearest_drive_m": float,
        "supermarket_nearest_walk_m": float,
        "supermarket_count": int,
        "car_sharing_nearest_walk_m": float,
        "bike_sharing_nearest_walk_m": float,
        "post_year": int,
        "post_month": int,
        "indoor_parking": int,
        "outdoor_parking": int,
    }

    text_fields = [
        "category",
        "property_type",
        "province",
        "region",
        "heating_type",
        "glazing_type",
        "facade_orientation",
        "terrace_orientation",
        "kitchen_equipment",
        "building_state",
        "epc",
        "availability",
        "flooding_area_type",
    ]

    boolean_fields = [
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
    ]

    for field, caster in numeric_fields.items():
        value = form_data.get(field)
        if value:
            data[field] = caster(value)

    for field in text_fields:
        value = form_data.get(field)
        if value:
            data[field] = value

    for field in boolean_fields:
        value = form_data.get(field)
        if value in ("true", "on", "1", "yes"):
            data[field] = True
        elif value in ("false", "0", "no"):
            data[field] = False

    return {"data": data}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
