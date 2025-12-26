from flask import Flask, request, render_template
import pandas as pd
from HeartDisease.Pipeline.Stage_H05_Data_Model_Predict import custom_data, DataModelPreidctPipeline
from HeartDisease import logger
from HeartDisease.Config.ConfigurationManager import ConfigurationManagerConfig

# ✅ Initialize Flask app
application = Flask(__name__)
app = application


# ✅ FIXED: Add decorator '@' before route
@app.route("/")
def index():
    # Make sure index.html is inside your templates/ folder
    return render_template("home.html")


# ✅ Prediction Route
@app.route('/predict_datapoint', methods=['GET', 'POST'])
def predict_datapoint():
    if request.method == 'GET':
        return render_template('home.html')
    else:
        logger.info('Revised Form Request: %s', request.form)

        data = custom_data(
            Chest_Pain=request.form.get('Chest_Pain'),
            Shortness_of_Breath=request.form.get('Shortness_of_Breath'),
            Fatigue=request.form.get('Fatigue'),
            Palpitations=request.form.get('Palpitations'),
            Dizziness=request.form.get('Dizziness'),
            Swelling=request.form.get('Swelling'),
            Pain_Arms_Jaw_Back=request.form.get('Pain_Arms_Jaw_Back'),
            Cold_Sweats_Nausea=request.form.get('Cold_Sweats_Nausea'),
            High_BP=request.form.get('High_BP'),
            High_Cholesterol=request.form.get('High_Cholesterol'),
            Diabetes=request.form.get('Diabetes'),
            Smoking=request.form.get('Smoking'),
            Obesity=request.form.get('Obesity'),
            Sedentary_Lifestyle=request.form.get('Sedentary_Lifestyle'),
            Family_History=request.form.get('Family_History'),
            Chronic_Stress=request.form.get('Chronic_Stress'),
            Gender=request.form.get('Gender'),
            Age=request.form.get('Age'),
        )

        pred_df = data.get_data_as_frame_data()
        logger.info(f'Prediction DataFrame: \n{pred_df}')

        logger.info("Before Prediction")

        # ✅ Create config and pass it into the prediction pipeline
        config = ConfigurationManagerConfig()
        predict_config = config.get_model_predict_config()
        prediction_pipeline = DataModelPreidctPipeline(predict_config)

        logger.info('Running Prediction...')
        results = prediction_pipeline.predict(pred_df)[0]  # Returns 0 or 1
        logger.info(f'Prediction Result: {results}')

        label = "🫀 Heart Disease Detected" if results == 1 else "✅ No Heart Disease"
        return render_template('home.html', results=label)


# ✅ Entry point
if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
