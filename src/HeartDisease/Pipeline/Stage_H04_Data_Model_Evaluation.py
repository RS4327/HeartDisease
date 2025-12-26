from HeartDisease.Config.ConfigurationManager import ConfigurationManagerConfig
from HeartDisease.Components.DataModelEvaluation import DataModelEvaluation
from HeartDisease import logger

Stage_Name = "Data Model Evaluation"


class DataModelEvaluationPipeline:
    def __init__(self):
        pass

    def main(self, model, x_test, y_test):
        """
        Executes the model evaluation stage.
        - Loads configuration
        - Creates evaluation component
        - Runs model evaluation
        - Returns evaluation metrics
        """
        try:
            # ✅ Load evaluation configuration
            config = ConfigurationManagerConfig()
            dataModelEvaluationConfig = config.get_model_evaluation_config()

            # ✅ Create instance of DataModelEvaluation
            model_evaluator = DataModelEvaluation(dataModelEvaluationConfig)

            # ✅ Run model evaluation
            evaluation_metrics = model_evaluator.ModelEvaluation(model, x_test, y_test)

            # ✅ Log success and return metrics
            logger.info("Model evaluation completed successfully.")
            return evaluation_metrics

        except Exception as e:
            logger.exception(e)
            raise e


if __name__ == "__main__":
    try:
        logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
        obj = DataModelEvaluationPipeline()
        # ⚠️ You’d normally call obj.main(model, x_test, y_test) here
        logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
    except Exception as e:
        logger.info(e)
        raise e
