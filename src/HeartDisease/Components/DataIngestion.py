import os
import pandas as pd
import numpy as np
from pathlib import Path
import requests 
from HeartDisease.Entity.Config_Entity import *

class DataIngestion:
    def __init__(self,config:DataIngestionConfig):
        self.config=config
    def DowloadCSVFile(self):
        url=self.config.raw_data_path
        local_data_path=self.config.local_data_path

        os.makedirs(os.path.dirname(local_data_path),exist_ok=True)
        response=requests.get(url)
        with open (local_data_path,'wb') as f:
            f.write(response.content)