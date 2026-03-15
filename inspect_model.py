import joblib
import pickle

try:
    print("--- ISO MODEL ---")
    iso = joblib.load('iso_model.joblib')
    print(type(iso))
    if hasattr(iso, 'feature_names_in_'):
        print("Features:", iso.feature_names_in_)
    if hasattr(iso, 'n_features_in_'):
        print("Num Features:", iso.n_features_in_)
except Exception as e:
    print("Error loading iso_model.joblib:", e)

print("\n--- SCALER ---")
try:
    scaler = joblib.load('scaler.joblib')
    print(type(scaler))
    if hasattr(scaler, 'feature_names_in_'):
        print("Features:", scaler.feature_names_in_)
    if hasattr(scaler, 'n_features_in_'):
        print("Num Features:", scaler.n_features_in_)
except Exception as e:
    print("Error loading scaler.joblib:", e)

print("\n--- TEMP PREDICTOR ---")
try:
    with open('temp_predictor.pkl', 'rb') as f:
        temp_model = pickle.load(f)
    print(type(temp_model))
    if hasattr(temp_model, 'feature_names_in_'):
        print("Features:", temp_model.feature_names_in_)
    if hasattr(temp_model, 'n_features_in_'):
        print("Num Features:", temp_model.n_features_in_)
except Exception as e:
    print("Error loading temp_predictor.pkl:", e)
