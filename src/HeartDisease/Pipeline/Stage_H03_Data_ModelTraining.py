from HeartDisease.Config.ConfigurationManager import ConfigurationManagerConfig
from HeartDisease.Components.DataModelTraining import DataModelTrain
from HeartDisease import logger

Stage_Name = "Data Model Training"

class DataModelTrainingPipeline:
    def __init__(self):
        pass

    def main(self, x_train, x_test, y_train, y_test):
        try:
            config = ConfigurationManagerConfig()
            dataModelConfig = config.get_model_training_config()

            # ✅ Create an instance of DataModelTrain
            model_trainer = DataModelTrain(dataModelConfig)

            # ✅ Call the method using the instance (not the class)
            best_model = model_trainer.ModelTraining(x_train, x_test, y_train, y_test)

            logger.info("Model training completed successfully.")
            return best_model 

        except Exception as e:
            logger.exception(e)
            raise e


if __name__ == "__main__":
    try:
        logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
        obj = DataModelTrainingPipeline()
        logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
    except Exception as e:
        logger.info(e)
        raise e
