import os 
from pathlib import Path 
from HeartDisease.Constant import *
from HeartDisease.Utils.common import *
from HeartDisease.Entity.Config_Entity import *


#os.chdir('c:\\Users\\RSR\\PYTHON\\Logistic_Regresssion_HeartDisease\\src')
class ConfigurationManagerConfig:
    def __init__(self,
                 config_path=CONFIG_FILE_PATH,
                 params_path=PARAMS_FILE_PATH
                 ):
        print(config_path)
        print(Path.cwd())
        
        self.config = Read_Yaml(Path(config_path))
        self.params = Read_Yaml(Path(params_path))

        create_directories([self.config.artifacts_root])
    
    def get_data_ingestion_config(self)->DataIngestionConfig:

        config=self.config.data_ingestion
        print(Path.cwd())
        print(self.config.data_ingestion.keys())
        data_ingestion_config=DataIngestionConfig(
            root_dir=config.root_dir,
            local_data_path=config.local_data_path,
            raw_data_path=config.raw_data_path
        )
        return data_ingestion_config
    
    def get_data_validation_preprocessing_config(self)->DataValidationPreprocessingConfig:
        config=self.config.data_validation_preprocessing

        data_validation_preprocessing=DataValidationPreprocessingConfig(
            root_dir=config.root_dir,
            validation_data_path=config.validation_data_path,
            preprocessing_data_path=config.preprocessing_data_path,
            status_data_path=config.status_data_path,
            data_test_size=config.data_test_size,
            data_random_state=config.data_random_state
        )
        return data_validation_preprocessing

    def get_model_training_config(self)->DataModelTainingConfig:
        config=self.config.data_model_training
        data_training_model=DataModelTainingConfig(
            root_dir=config.root_dir,
            model_training_path=config.model_training_path,
            model_saving_path=config.model_saving_path,
            model_status_path=config.model_status_path,
            C=config.C,
            solver=config.solver,
            max_iter=config.max_iter
        ) 
        return data_training_model
    def get_model_evaluation_config(self)->DataModelEvaluationConfig:
        config=self.config.data_model_Evaluation
        data_model_evalution=DataModelEvaluationConfig(
            model_save_path=config.model_save_path
        )
        return data_model_evalution
    def get_model_predict_config(self)->ModelPredictConfig:
        config=self.config.data_predict_pipeline
        data_predict_pipeline=ModelPredictConfig(
            model_load_path=config.model_load_path,
            scaler_load_path=config.scaler_load_path,
            metrics_load_path=config.metrics_load_path
        )
        return data_predict_pipeline