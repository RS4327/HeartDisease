import os
import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV
from HeartDisease.Entity.Config_Entity import DataModelTainingConfig
from HeartDisease.Utils.common import *
from pathlib import Path
import sys
import pickle
sys.stdout.reconfigure(encoding='utf-8')
  


class DataModelTrain:
    def __init__(self,config=DataModelTainingConfig):
        self.config=config
    
    def ModelTraining(self,x_train,x_test,y_train,y_test):
        model_path=Path(self.config.model_saving_path)
        model_dir_path=os.path.dirname(model_path)
        os.makedirs(model_dir_path,exist_ok=True)
        #params={'C':self.config.C,'solver':self.config.solver}
        #grid=GridSearchCV(LogisticRegression(max_iter=self.config.max_iter,param_grid=params,cv=5,scoring='roc_auc'))
        #grid.fit(x_train, y_train)

        params = {
            'C': self.config.C,  # from params.yaml e.g. [0.01, 0.1, 1, 10, 100]
            'solver': [self.config.solver]
        }

        # ✅ Create base model (no param_grid here)
        log_reg = LogisticRegression(max_iter=self.config.max_iter)

        # ✅ Pass parameter grid to GridSearchCV
        grid = GridSearchCV(
            estimator=log_reg,
            param_grid=params,
            cv=5,
            scoring='roc_auc',
            n_jobs=-1
        )


        grid.fit(x_train, y_train)

        # ✅ Get best results
        best_params = grid.best_params_
        best_model = grid.best_estimator_
        best_score = grid.best_score_

        # Log them
        logger.info(f"✅ Best Parameters: {best_params}")
        logger.info(f"✅ Best Cross-Validation ROC-AUC: {best_score:.4f}")

        # Evaluate on test data
        test_score = best_model.score(x_test, y_test)
        logger.info(f"✅ Test Accuracy: {test_score:.4f}")

        # ✅ Return both model and params
        with open(self.config.model_saving_path, 'wb') as f:
            pickle.dump(grid.best_estimator_, f)

        print("✅ Model Trained & Saved.")
        return grid.best_estimator_ 
        #return grid.best_estimator_

