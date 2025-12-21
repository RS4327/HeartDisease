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
    


    