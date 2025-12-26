from pathlib import Path
import os
from dataclasses import dataclass

@dataclass
class DataIngestionConfig:
    root_dir:Path
    local_data_path:Path
    raw_data_path:Path
@dataclass
class DataValidationPreprocessingConfig:
    root_dir:Path
    validation_data_path: Path
    preprocessing_data_path:Path
    status_data_path:str
    data_test_size:float
    data_random_state:int
@dataclass
class DataModelTainingConfig:
    root_dir: Path
    model_training_path: Path
    model_saving_path: Path
    model_status_path: str
    C: list
    solver: str
    max_iter: int

@dataclass
class DataModelEvaluationConfig:
    model_save_path: Path
@dataclass 
class ModelPredictConfig:
    model_load_path: Path
    scaler_load_path: Path
    metrics_load_path: Path

    