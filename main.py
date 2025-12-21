from HeartDisease import logger
from HeartDisease.Pipeline.Stage_H01_Data_Ingestion import DataIngestionPipeLine
from HeartDisease.Pipeline.Stage_H02_Data_Validation_PreProcessing import DataValidationPreProcessingPipeLine
# from HeartDisease.Pipeline.stage_04_data_modeling import DataModelingPipeline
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


Stage_Name=" Data PreProcessing"

try :
    logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
    obj=DataValidationPreProcessingPipeLine()
    obj.main()
    logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
except Exception as e:
    logger.info(e)
    raise e


# Stage_Name='Data Modeling'
# try :
    
#     logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
#     obj=DataModelingPipeline()
#     obj.main()
#     logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
# except Exception as e:
#     logger.info(e)
#     raise e

# Stage_Name='Data Drift'
# try :
    
#     logger.info(f">>>>>>>>>> Stage : {Stage_Name} Started <<<<<<<<<<")
#     obj=DataDriftPipeline()
#     obj.main()
#     logger.info(f">>>>>>>>>> Stage : {Stage_Name} Completed Successfully <<<<<<<<<<")
# except Exception as e:
#     logger.info(e)
#     raise e