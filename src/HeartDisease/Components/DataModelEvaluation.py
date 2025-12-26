import os
import sys
from pathlib import Path
from HeartDisease.Constant import *
from HeartDisease.Utils.common import *
from HeartDisease.Entity.Config_Entity import *
from sklearn.metrics import accuracy_score,classification_report,roc_auc_score
import json
import pickle 
from HeartDisease import logger


class DataModelEvaluation:
    def __init__(self,config:DataModelEvaluationConfig):
        self.config=config
    def ModelEvaluation(self,model,x_test,y_test):
        y_pred=model.predict(x_test)
        y_prob=model.predict_proba(x_test)[:,1]
        auc=roc_auc_score(y_test,y_prob)
        report=classification_report(y_test,y_pred,output_dict=True)
        logger.info("✅ Model Evaluation Completed.")
        #logger.info("ROC-AUC:", auc)
        logger.info(f"ROC-AUC: {auc:.4f}")

        #config = yaml.safe_load(open('config.yaml'))
        metrics_path = self.config.model_save_path

        

        logger.info(f"Metrics saved at {metrics_path}")
         # ✅ Save metrics
        metrics = {"roc_auc": float(auc)}
        with open(metrics_path, 'w') as f:
            json.dump({'roc_auc': auc, 'report': report}, f)
        logger.info(f"Metrics saved at {metrics_path}")

            # ✅ Return metrics
        return metrics


