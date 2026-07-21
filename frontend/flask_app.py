import requests
from flask import Flask, render_template, request

from frontend import front_config as config

app = Flask(__name__)

REQUIRED_FORM_FIELDS = {
    "category": "property type",
    "postal_code": "postal code",
    "province": "province",
    "region": "region",
    "bedrooms": "bedrooms",
    "livable_surface": "total habitable surface",
}

NON_NEGATIVE_FORM_FIELDS = {
    "postal_code": "postal code",
    "bedrooms": "bedrooms",
    "livable_surface": "total habitable surface",
    "floor": "floor",
    "number_of_floors": "total floors in building",
    "build_year": "construction year",
    "facades": "facades",
    "garden_surface": "garden surface",
    "terrace_surface": "terrace surface",
    "total_land_surface": "total land surface",
}

@app.get("/")
def index():
	return render_template("index.html")

@app.get("/how")
def how():
    return render_template("how.html")

@app.get("/contact")
def contact():
    return render_template("contact.html")

@app.get("/predict")
def predict_form():
	return render_template("predict.html")

@app.post("/predict")
def predict():
	missing_fields = get_missing_required_fields(request.form)
	if missing_fields:
		return render_template(
			"predict.html",
			error=f"Please fill in the required fields: {', '.join(missing_fields)}.",
			form=request.form,
		)

	negative_fields = get_negative_numeric_fields(request.form)
	if negative_fields:
		return render_template(
			"predict.html",
			error=f"Please enter zero or positive values for: {', '.join(negative_fields)}.",
			form=request.form,
		)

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
	
def get_missing_required_fields(form_data):
    return [
        label
        for field, label in REQUIRED_FORM_FIELDS.items()
        if not form_data.get(field)
    ]

def get_negative_numeric_fields(form_data):
    negative_fields = []

    for field, label in NON_NEGATIVE_FORM_FIELDS.items():
        value = form_data.get(field)
        if not value:
            continue
        try:
            if float(value) < 0:
                negative_fields.append(label)
        except ValueError:
            negative_fields.append(label)

    return negative_fields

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
        if value == "true":
            data[field] = True
        elif value == "false":
            data[field] = False

    for field in ("indoor_parking", "outdoor_parking"):
        value = form_data.get(field)
        if value == "true":
            data[field] = 1
        elif value == "false":
            data[field] = 0

    return {"data": data}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
