from HeartDisease.Entity.Config_Entity import DataIngestionConfig
from HeartDisease.Config.ConfigurationManager import ConfigurationManagerConfig
from HeartDisease.Components.DataPreProcessing import DataValidationPreProcessing
from HeartDisease import logger

Stage_Name ="Data Validation PreProcessing"


class DataValidationPreProcessingPipeLine:
    def __init__(self):
        pass
    def main(self):

        try:
            config = ConfigurationManagerConfig()
            data_validation_preprocessing_config = config.get_data_validation_preprocessing_config()
            data_ingestion = DataValidationPreProcessing(config=data_validation_preprocessing_config)
            validation=data_ingestion.DataValdationCheck()
            x_train,x_test,y_train,y_test=data_ingestion.DataPreProcessing()
            return x_train, x_test, y_train, y_test  # ✅ Make sure to return this tuple
        except Exception as e:
            raise e


if __name__=="__main__":
    try :
        logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
        obj=DataValidationPreProcessingPipeLine()
        x_train, x_test, y_train, y_test = obj.main()
        # ✅ Print shapes or sample data
        # logger.info("X_train shape:", x_train.shape)
        # logger.info("X_test shape:", x_test.shape)
        # logger.info("y_train shape:", y_train.shape)
        # logger.info("y_test shape:", y_test.shape)

        logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
    except Exception as e:
        logger.info(e)
        raise e
        

