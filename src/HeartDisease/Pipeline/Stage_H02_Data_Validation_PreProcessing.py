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
            dataframe=data_ingestion.DataPreProcessing()
            
        except Exception as e:
            raise e


if __name__=="__main__":
    try :
        logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
        obj=DataValidationPreProcessingPipeLine()
        obj.main()
        logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
    except Exception as e:
        logger.info(e)
        raise e
        

