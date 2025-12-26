import pandas as pd
import numpy as np
import os 
from HeartDisease import logger
from HeartDisease.Utils.common import load_object
from HeartDisease.Entity.Config_Entity import *
import sys 


class DataModelPreidctPipeline:
    def __init__(self,config:ModelPredictConfig):
        self.config=config

        

    def predict(self, features: pd.DataFrame):
        """
        Load model and preprocessor, scale input features, and return predictions.
        Optionally prints model metrics from previous evaluation.
        """
        try:
            # ✅ Load model, preprocessor, and metrics
            logger.info("Loading trained model, scaler, and metrics...")
            model = load_object(self.config.model_load_path)
            preprocessor = load_object(self.config.scaler_load_path)

            # ✅ Metrics (optional)
            metrics = None
            if self.config.metrics_load_path is not None:
                try:
                    metrics = load_object(self.config.metrics_load_path)
                    logger.info(f"Loaded model evaluation metrics: {metrics}")
                except Exception as e:
                    logger.warning(f"Could not load metrics.pkl: {e}")

            # ✅ Scale input features
            logger.info("Scaling input features...")
            data_scaled = preprocessor.transform(features.to_numpy())

            # ✅ Make predictions
            preds = model.predict(data_scaled)

            logger.info("Prediction completed successfully.")
            return preds, metrics

        except Exception as e:
            logger.exception("Error occurred during prediction.")
            raise e


class custom_data:
    def __init__(self, Chest_Pain, Shortness_of_Breath, Fatigue, Palpitations, Dizziness, Swelling, Pain_Arms_Jaw_Back, Cold_Sweats_Nausea, High_BP, High_Cholesterol, Diabetes, Smoking, Obesity, Sedentary_Lifestyle, Family_History, Chronic_Stress, Gender, Age, Heart_Risk=None):

        self.Chest_Pain=int(Chest_Pain)
        self.Shortness_of_Breath=int(Shortness_of_Breath)
        self.Fatigue=int(Fatigue)
        self.Palpitations=int(Palpitations)
        self.Dizziness=int(Dizziness)
        self.Swelling=int(Swelling)
        self.Pain_Arms_Jaw_Back=int(Pain_Arms_Jaw_Back)
        self.Cold_Sweats_Nausea=int(Cold_Sweats_Nausea)
        self.High_BP=int(High_BP)
        self.High_Cholesterol=int(High_Cholesterol)
        self.Diabetes=int(Diabetes)
        self.Smoking=int(Smoking)
        self.Obesity=int(Obesity)
        self.Sedentary_Lifestyle=int(Sedentary_Lifestyle)
        self.Family_History=int(Family_History)
        self.Chronic_Stress=int(Chronic_Stress)
        self.Gender=int(Gender)
        self.Age=int(Age)
        self.Heart_Risk    = int(Heart_Risk) if Heart_Risk is not None else None

    def get_data_as_frame_data(self):
        data_dict = {
            'Chest_Pain':[self.Chest_Pain],
            'Shortness_of_Breath':[self.Shortness_of_Breath],
            'Fatigue':[self.Fatigue],
            'Palpitations':[self.Palpitations],
            'Dizziness':[self.Dizziness],
            'Swelling':[self.Swelling],
            'Pain_Arms_Jaw_Back':[self.Pain_Arms_Jaw_Back],
            'Cold_Sweats_Nausea':[self.Cold_Sweats_Nausea],
            'High_BP':[self.High_BP],
            'High_Cholesterol':[self.High_Cholesterol],
            'Diabetes':[self.Diabetes],
            'Smoking':[self.Smoking],
            'Obesity':[self.Obesity],
            'Sedentary_Lifestyle':[self.Sedentary_Lifestyle],
            'Family_History':[self.Family_History],
            'Chronic_Stress':[self.Chronic_Stress],
            'Gender':[self.Gender],
            'Age':[self.Age]
        }
        if self.Heart_Risk is not None:
            data_dict['Heart_Risk'] = [self.Heart_Risk]
        return pd.DataFrame(data_dict)


