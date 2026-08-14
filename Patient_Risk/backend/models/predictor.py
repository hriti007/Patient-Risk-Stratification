import random
import numpy as np
import pickle
import os
import logging

# Try to import joblib for better pickle compatibility
try:
    import joblib
    HAS_JOBLIB = True
except ImportError:
    HAS_JOBLIB = False

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_pickle_file(filepath):
    """Load a pickle file using joblib if available, otherwise standard pickle"""
    if HAS_JOBLIB:
        try:
            return joblib.load(filepath)
        except Exception:
            pass
    # Fallback to standard pickle
    with open(filepath, 'rb') as f:
        return pickle.load(f)

class AlzheimerPredictor:
    """Alzheimer's disease risk predictor using XGBoost model"""

    def __init__(self):
        """Initialize and load the trained model and scaler"""
        model_dir = os.path.join(os.path.dirname(__file__), 'trained')
        model_path = os.path.join(model_dir, 'alzheimer_model.pkl')
        scaler_path = os.path.join(model_dir, 'alzheimer_scaler.pkl')
        features_path = os.path.join(model_dir, 'alzheimer_features.pkl')

        self.model = None
        self.scaler = None
        self.feature_names = None
        self.use_real_model = False

        # Load model (critical)
        try:
            if os.path.exists(model_path):
                self.model = load_pickle_file(model_path)
                logger.info("✓ Alzheimer's model loaded successfully")
                self.use_real_model = True
            else:
                logger.warning("⚠ Alzheimer's model not found, using mock predictions")
        except Exception as e:
            logger.error(f"✗ Error loading Alzheimer's model: {e}")
            self.use_real_model = False

        # Load scaler (optional - can work without it)
        try:
            if os.path.exists(scaler_path):
                self.scaler = load_pickle_file(scaler_path)
                logger.info("✓ Alzheimer's scaler loaded successfully")
        except Exception as e:
            logger.warning(f"⚠ Could not load Alzheimer's scaler (will proceed without scaling): {e}")
            self.scaler = None

        # Load feature names (optional - has default order)
        try:
            if os.path.exists(features_path):
                self.feature_names = load_pickle_file(features_path)
                logger.info(f"✓ Alzheimer feature names loaded: {len(self.feature_names)} features")
        except Exception as e:
            logger.warning(f"⚠ Could not load feature names (using default order): {e}")
            self.feature_names = None

    def predict(self, data):
        """
        Predict Alzheimer's risk

        Args:
            data: dict with 10 required user inputs:
                - age, family_history, mmse, forgetfulness, confusion,
                - disorientation, depression, hypertension, cholesterol_total, education_level

        Returns:
            dict with 'score' (0-100), 'risk_level', 'confidence', and 'factors'
        """
        if not self.use_real_model or self.model is None:
            return self._mock_predict(data)

        try:
            # Prepare all 37 features
            features = self._prepare_features(data)

            # Scale features
            if self.scaler:
                features_scaled = self.scaler.transform([features])
            else:
                features_scaled = [features]

            # Get prediction (0 = low risk, 1 = high risk)
            prediction = int(self.model.predict(features_scaled)[0])

            # Get probabilities
            if hasattr(self.model, 'predict_proba'):
                proba = self.model.predict_proba(features_scaled)[0]
                low_risk_prob = float(proba[0]) * 100
                high_risk_prob = float(proba[1]) * 100
                confidence = float(np.max(proba)) * 100
                risk_score = high_risk_prob
            else:
                confidence = 85.0
                risk_score = prediction * 100
                low_risk_prob = 100 - risk_score
                high_risk_prob = risk_score

            # Determine risk level
            risk_level = 'High Risk' if prediction == 1 else 'Low Risk'

            return {
                'score': round(risk_score, 1),
                'risk_level': risk_level,
                'confidence': round(confidence, 2),
                'prediction': prediction,
                'probabilities': {
                    'low_risk': round(low_risk_prob, 2),
                    'high_risk': round(high_risk_prob, 2)
                },
                'interpretation': f"{risk_level} of Alzheimer's (Confidence: {confidence:.2f}%)",
                'factors': self._calculate_factors(data, risk_score)
            }

        except Exception as e:
            logger.error(f"✗ Alzheimer prediction error: {e}")
            import traceback
            traceback.print_exc()
            return self._mock_predict(data)

    def _prepare_features(self, data):
        """
        Prepare all 37 features from 10 user inputs.

        Required user inputs:
        - age, family_history, mmse, forgetfulness, confusion,
        - disorientation, depression, hypertension, cholesterol_total, education_level

        Remaining features are auto-filled with sensible defaults.
        Engineered features are calculated from base features.
        """
        # Extract 10 required user inputs
        age = float(data.get('age', 75))
        family_history = float(data.get('family_history', 0))
        mmse = float(data.get('mmse', 25))
        forgetfulness = float(data.get('forgetfulness', 0))
        confusion = float(data.get('confusion', 0))
        disorientation = float(data.get('disorientation', 0))
        depression = float(data.get('depression', 0))
        hypertension = float(data.get('hypertension', 0))
        cholesterol_total = float(data.get('cholesterol_total', 200))
        education_level = float(data.get('education_level', 2))

        # Auto-fill remaining base features with sensible defaults
        gender = float(data.get('gender', 0))  # 0 = Female, 1 = Male
        ethnicity = float(data.get('ethnicity', 0))  # 0-3
        bmi = float(data.get('bmi', 27.0))
        smoking = float(data.get('smoking', 0))
        alcohol_consumption = float(data.get('alcohol_consumption', 5.0))
        physical_activity = float(data.get('physical_activity', 5.0))
        diet_quality = float(data.get('diet_quality', 5.0))
        sleep_quality = float(data.get('sleep_quality', 7.0))
        cardiovascular_disease = float(data.get('cardiovascular_disease', 0))
        diabetes = float(data.get('diabetes', 0))
        head_injury = float(data.get('head_injury', 0))
        systolic_bp = float(data.get('systolic_bp', 130))
        diastolic_bp = float(data.get('diastolic_bp', 80))
        cholesterol_ldl = float(data.get('cholesterol_ldl', 100))
        cholesterol_hdl = float(data.get('cholesterol_hdl', 50))
        cholesterol_triglycerides = float(data.get('cholesterol_triglycerides', 150))
        functional_assessment = float(data.get('functional_assessment', 5.0))
        memory_complaints = float(data.get('memory_complaints', forgetfulness))  # Default to forgetfulness
        behavioral_problems = float(data.get('behavioral_problems', 0))
        adl = float(data.get('adl', 5.0))
        personality_changes = float(data.get('personality_changes', 0))
        difficulty_completing_tasks = float(data.get('difficulty_completing_tasks', 0))

        # Calculate engineered features
        age_mmse_interaction = age * mmse
        age_fa_interaction = age * functional_assessment
        mmse_adl_interaction = mmse * adl
        cognitive_risk_score = memory_complaints + behavioral_problems + forgetfulness
        cardiovascular_risk = hypertension + diabetes + cardiovascular_disease

        # Build feature dict with all 37 features
        feature_dict = {
            'Age': age,
            'Gender': gender,
            'Ethnicity': ethnicity,
            'EducationLevel': education_level,
            'BMI': bmi,
            'Smoking': smoking,
            'AlcoholConsumption': alcohol_consumption,
            'PhysicalActivity': physical_activity,
            'DietQuality': diet_quality,
            'SleepQuality': sleep_quality,
            'FamilyHistoryAlzheimers': family_history,
            'CardiovascularDisease': cardiovascular_disease,
            'Diabetes': diabetes,
            'Depression': depression,
            'HeadInjury': head_injury,
            'Hypertension': hypertension,
            'SystolicBP': systolic_bp,
            'DiastolicBP': diastolic_bp,
            'CholesterolTotal': cholesterol_total,
            'CholesterolLDL': cholesterol_ldl,
            'CholesterolHDL': cholesterol_hdl,
            'CholesterolTriglycerides': cholesterol_triglycerides,
            'MMSE': mmse,
            'FunctionalAssessment': functional_assessment,
            'MemoryComplaints': memory_complaints,
            'BehavioralProblems': behavioral_problems,
            'ADL': adl,
            'Confusion': confusion,
            'Disorientation': disorientation,
            'PersonalityChanges': personality_changes,
            'DifficultyCompletingTasks': difficulty_completing_tasks,
            'Forgetfulness': forgetfulness,
            'Age_MMSE_interaction': age_mmse_interaction,
            'Age_FA_interaction': age_fa_interaction,
            'MMSE_ADL_interaction': mmse_adl_interaction,
            'Cognitive_Risk_Score': cognitive_risk_score,
            'Cardiovascular_Risk': cardiovascular_risk
        }

        # If we have feature names from training, use exact order
        if self.feature_names and isinstance(self.feature_names, list):
            return [feature_dict.get(name, 0) for name in self.feature_names]

        # Fallback: return in default order (37 features)
        return list(feature_dict.values())

    def _calculate_factors(self, data, risk_score):
        """Calculate contribution of each factor to the risk score"""
        age = data.get('age', 75)
        mmse = data.get('mmse', 25)
        family_history = data.get('family_history', 0)
        forgetfulness = data.get('forgetfulness', 0)
        confusion = data.get('confusion', 0)
        hypertension = data.get('hypertension', 0)

        # MMSE interpretation
        if mmse >= 24:
            cognitive_status = 'Normal'
        elif mmse >= 18:
            cognitive_status = 'Mild Impairment'
        elif mmse >= 10:
            cognitive_status = 'Moderate Impairment'
        else:
            cognitive_status = 'Severe Impairment'

        return {
            'age_risk': 'Elevated' if age >= 75 else 'Moderate' if age >= 65 else 'Normal',
            'cognitive_status': cognitive_status,
            'mmse_score': mmse,
            'family_history': 'Yes' if family_history else 'No',
            'memory_symptoms': 'Present' if forgetfulness or confusion else 'Absent',
            'cardiovascular_factors': 'Present' if hypertension else 'Absent'
        }

    def _mock_predict(self, data):
        """Fallback mock prediction using same input fields"""
        age = data.get('age', 75)
        mmse = data.get('mmse', 25)
        family_history = data.get('family_history', 0)
        forgetfulness = data.get('forgetfulness', 0)
        confusion = data.get('confusion', 0)
        disorientation = data.get('disorientation', 0)
        depression = data.get('depression', 0)
        hypertension = data.get('hypertension', 0)

        # Calculate mock risk score
        base_score = 20

        # Age factor
        if age >= 80:
            base_score += 25
        elif age >= 70:
            base_score += 15
        elif age >= 65:
            base_score += 10

        # MMSE factor (lower is worse)
        if mmse < 18:
            base_score += 30
        elif mmse < 24:
            base_score += 20
        elif mmse < 27:
            base_score += 10

        # Risk factors
        if family_history:
            base_score += 15
        if forgetfulness:
            base_score += 10
        if confusion:
            base_score += 10
        if disorientation:
            base_score += 10
        if depression:
            base_score += 5
        if hypertension:
            base_score += 5

        base_score += random.randint(-5, 5)
        score = max(0, min(100, base_score))

        # Determine risk level (binary like real model)
        prediction = 1 if score >= 50 else 0
        risk_level = 'High Risk' if prediction == 1 else 'Low Risk'
        confidence = 75 + random.randint(0, 20)

        return {
            'score': round(score, 1),
            'risk_level': risk_level,
            'confidence': round(confidence, 2),
            'prediction': prediction,
            'probabilities': {
                'low_risk': round(100 - score, 2),
                'high_risk': round(score, 2)
            },
            'interpretation': f"{risk_level} of Alzheimer's (Confidence: {confidence:.2f}%)",
            'factors': self._calculate_factors(data, score)
        }


class DiabetesPredictor:
    """Diabetes risk predictor using RandomForest model"""

    def __init__(self):
        """Initialize and load the trained model and scaler"""
        model_dir = os.path.join(os.path.dirname(__file__), 'trained')
        model_path = os.path.join(model_dir, 'diabetes_model.pkl')
        scaler_path = os.path.join(model_dir, 'diabetes_scaler.pkl')

        self.model = None
        self.scaler = None
        self.use_real_model = False

        # Load model (critical)
        try:
            if os.path.exists(model_path):
                self.model = load_pickle_file(model_path)
                logger.info("✓ Diabetes model loaded successfully")
                self.use_real_model = True
            else:
                logger.warning("⚠ Diabetes model not found, using mock predictions")
        except Exception as e:
            logger.error(f"✗ Error loading Diabetes model: {e}")
            self.use_real_model = False

        # Load scaler (optional - can work without it but less accurate)
        try:
            if os.path.exists(scaler_path):
                self.scaler = load_pickle_file(scaler_path)
                logger.info("✓ Diabetes scaler loaded successfully")
        except Exception as e:
            logger.warning(f"⚠ Could not load Diabetes scaler (will proceed without scaling): {e}")
            self.scaler = None

    def predict(self, data):
        """
        Predict diabetes risk

        Args:
            data: dict with medical features

        Returns:
            dict with 'score', 'risk_level', 'confidence', and 'factors'
        """
        if not self.use_real_model or self.model is None:
            return self._mock_predict(data)

        try:
            # Prepare features in exact order as training
            features = self._prepare_features(data)

            # Scale features
            if self.scaler:
                features_scaled = self.scaler.transform([features])
            else:
                features_scaled = [features]

            # Get prediction (0 or 1)
            prediction_class = self.model.predict(features_scaled)[0]

            # Get probability
            if hasattr(self.model, 'predict_proba'):
                proba = self.model.predict_proba(features_scaled)[0]
                # Probability of diabetic class (class 1)
                probability_diabetic = float(proba[1])
                confidence = float(np.max(proba))
                risk_score = probability_diabetic * 100
            else:
                probability_diabetic = float(prediction_class)
                confidence = 0.85
                risk_score = probability_diabetic * 100

            # Determine risk level
            if risk_score < 30:
                risk_level = 'Low Risk'
            elif risk_score < 60:
                risk_level = 'Moderate Risk'
            else:
                risk_level = 'High Risk'

            return {
                'score': round(risk_score, 1),
                'risk_level': risk_level,
                'confidence': round(confidence, 2),
                'prediction_class': 'Diabetic' if prediction_class == 1 else 'Not Diabetic',
                'probability_diabetic': round(probability_diabetic, 4),
                'factors': self._calculate_factors(data)
            }

        except Exception as e:
            logger.error(f"✗ Diabetes prediction error: {e}")
            return self._mock_predict(data)

    def _prepare_features(self, data):
        """
        Prepare features in exact order as training:
        1. Pregnancies
        2. Glucose
        3. BloodPressure
        4. SkinThickness
        5. Insulin
        6. BMI
        7. DiabetesPedigreeFunction
        8. Age
        """
        return [
            float(data.get('pregnancies', 0)),
            float(data.get('glucose', 100)),
            float(data.get('blood_pressure', 80)),
            float(data.get('skin_thickness', 20)),
            float(data.get('insulin', 80)),
            float(data.get('bmi', 25)),
            float(data.get('diabetes_pedigree', 0.5)),
            float(data.get('age', 45))
        ]

    def _calculate_factors(self, data):
        """Calculate clinical factors for display"""
        glucose = data.get('glucose', 100)
        bmi = data.get('bmi', 25)
        age = data.get('age', 45)

        # Glucose status
        if glucose > 126:
            glucose_status = 'Diabetic Range'
        elif glucose >= 100:
            glucose_status = 'Pre-diabetic'
        else:
            glucose_status = 'Normal'

        # BMI category
        if bmi >= 30:
            bmi_category = 'Obese'
        elif bmi >= 25:
            bmi_category = 'Overweight'
        else:
            bmi_category = 'Normal'

        # Age risk
        age_risk = 'Elevated' if age > 45 else 'Normal'

        return {
            'glucose_status': glucose_status,
            'bmi_category': bmi_category,
            'age_risk': age_risk
        }

    def _mock_predict(self, data):
        """Fallback mock prediction"""
        age = data.get('age', 45)
        bmi = data.get('bmi', 25)
        glucose = data.get('glucose', 100)
        blood_pressure = data.get('blood_pressure', 80)
        insulin = data.get('insulin', 80)
        pregnancies = data.get('pregnancies', 0)

        base_score = 10
        if age > 60:
            base_score += 20
        elif age > 45:
            base_score += 10

        if bmi > 35:
            base_score += 30
        elif bmi > 30:
            base_score += 20
        elif bmi > 25:
            base_score += 10

        if glucose > 140:
            base_score += 35
        elif glucose > 126:
            base_score += 25
        elif glucose > 100:
            base_score += 10

        if blood_pressure > 90:
            base_score += 10
        elif blood_pressure > 80:
            base_score += 5

        if insulin > 150:
            base_score += 15
        elif insulin > 100:
            base_score += 8

        if pregnancies > 3:
            base_score += 5

        base_score += random.randint(-3, 3)
        score = max(0, min(100, base_score))

        if score < 30:
            risk_level = 'Low Risk'
        elif score < 60:
            risk_level = 'Moderate Risk'
        else:
            risk_level = 'High Risk'

        return {
            'score': round(score, 1),
            'risk_level': risk_level,
            'confidence': round(random.uniform(0.80, 0.96), 2),
            'factors': {
                'glucose_status': 'High' if glucose > 126 else 'Normal' if glucose < 100 else 'Pre-diabetic',
                'bmi_category': 'Obese' if bmi > 30 else 'Overweight' if bmi > 25 else 'Normal',
                'age_risk': 'Elevated' if age > 45 else 'Normal'
            }
        }
