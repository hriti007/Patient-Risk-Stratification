import pickle
import os

# Load feature names
with open('../Models/feature_names.pkl', 'rb') as f:
    features = pickle.load(f)
    print("Alzheimer's Model Features:")
    print(features)
    print(f"\nTotal features: {len(features) if hasattr(features, '__len__') else 'N/A'}")

# Check scaler
with open('../Models/scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)
    print(f"\nScaler type: {type(scaler).__name__}")
    if hasattr(scaler, 'n_features_in_'):
        print(f"Number of features: {scaler.n_features_in_}")
    if hasattr(scaler, 'feature_names_in_'):
        print(f"Feature names: {scaler.feature_names_in_}")

# Check models
print("\n" + "="*50)
with open('../Models/alzheimers_xgboost_model.pkl', 'rb') as f:
    alz_model = pickle.load(f)
    print(f"Alzheimer's Model Type: {type(alz_model).__name__}")
    if hasattr(alz_model, 'n_features_in_'):
        print(f"Expected features: {alz_model.n_features_in_}")

with open('../Models/diabetes_model.pkl', 'rb') as f:
    diab_model = pickle.load(f)
    print(f"\nDiabetes Model Type: {type(diab_model).__name__}")
    if hasattr(diab_model, 'n_features_in_'):
        print(f"Expected features: {diab_model.n_features_in_}")
