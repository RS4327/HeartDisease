from HeartDisease import logger
from HeartDisease.Pipeline.Stage_H01_Data_Ingestion import DataIngestionPipeLine
from HeartDisease.Pipeline.Stage_H02_Data_Validation_PreProcessing import DataValidationPreProcessingPipeLine
from HeartDisease.Pipeline.Stage_H03_Data_ModelTraining import DataModelTrainingPipeline
# from HeartDisease.Pipeline.stage_05_data_dript import DataDriftPipeline

Stage_Name ='Data Ingestion'

try :
    logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
    obj=DataIngestionPipeLine()
    obj.main()
    logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
except Exception as e:
    logger.info(e)
    raise e


Stage_Name=" Data Validation PreProcessing"

try :
    logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
    obj=DataValidationPreProcessingPipeLine()
    #obj.main()
    x_train, x_test, y_train, y_test = obj.main()
        # ✅ Print shapes or sample data
      
    logger.info(f"x_train shape: {x_train.shape}")
    logger.info(f"x_test shape: {x_test.shape}")
    logger.info(f"y_train shape: {y_train.shape}")
    logger.info(f"y_test shape: {y_test.shape}")
    logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
except Exception as e:
    logger.info(e)
    raise e


Stage_Name='Data Model Training'
try :
    
    logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
    obj=DataModelTrainingPipeline()
    obj.main(x_train, x_test, y_train, y_test)
    logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
except Exception as e:
    logger.info(e)
    raise e

# Stage_Name='Data Drift'
# try :
    
#     logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
#     obj=DataDriftPipeline()
#     obj.main()
#     logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
# except Exception as e:
#     logger.info(e)
#     raise e