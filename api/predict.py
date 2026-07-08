# Contains the code used to predict
import sys
import joblib
import numpy as np
import pandas as pd

from api import config
from api import features_engineer as feat

sys.modules["__main__"].nan_to_object = config.nan_to_object
sys.modules["__main__"].to_str = config.to_str

model = joblib.load(config.MODEL_PATH)

def prepare_input(property_data):
	data = config.API_INPUT_DEFAULT.copy()
	data.update(property_data)
	if data["category"] == "apartment":
		data["category"] = "appartment"
	return pd.DataFrame([data])

def predict_price(property_data):
	df = prepare_input(property_data)
	category = df.at[0, "category"]
	if category in config.CATEGORIES_OUT_OF_SCOPE:
		raise ValueError(f"category '{category}' is not supported for prediction")
	df = feat.engineer_features(df)
	log_prediction = model.predict(df)
	price = np.expm1(log_prediction[0])
	return int(round(price))

def main():
	pass

if __name__ == "__main__":
	main()





