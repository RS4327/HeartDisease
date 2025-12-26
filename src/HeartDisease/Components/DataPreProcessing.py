import os 
import sys
from pathlib import Path
from HeartDisease.Entity.Config_Entity import *
from HeartDisease.Utils.common import * 
import yaml
import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
import seaborn  as sns
import matplotlib.pyplot as plt
import requests
from sklearn.preprocessing import StandardScaler,LabelEncoder
from sklearn.model_selection import train_test_split
import pickle




class DataValidationPreProcessing:
    def __init__(self,config:DataValidationPreprocessingConfig):
        self.config=config

        #create_directories([self.config.root_dir])
    def DataValdationCheck(self):
        validation_status = False

        data_path = Path(self.config.validation_data_path)
        status_path = self.config.status_data_path

        # create directory for status file
        os.makedirs(os.path.dirname(status_path), exist_ok=True)

        # check data file
        if not os.path.exists(data_path):
            raise FileNotFoundError(f"Validation file not found at {data_path}")
        else:
            validation_status = True
        
           # check exact file name
        if data_path.name != "data_ingestion.csv":
            raise ValueError(
                f"Expected file name 'data_ingestion.csv' but got '{data_path.name}'"
            )

        # write validation status (CORRECT PATH)
        with open(status_path, "w", encoding="utf-8") as f:
            f.write(f"Validation Status : {validation_status}")

        print("Validation status written successfully")
    def DataPreProcessing(self):
        csv=self.config.validation_data_path
        logger.info(f"\n *************** Data Frame Creation / Data Frame Information ***************\n")
        df=pd.read_csv(csv) 
        logger.info(f"Data Frame {df.head(1)}")
        logger.info(df.info())
        logger.info(f" ***************  Checking the Missing Values ******************* ")
        #logger.info(f"\n{df.isnull().sum()}")
        if df.isnull().sum().sum()>0:
            logger.info(f"\n There are few null values and hanlding the feature wise")
            # for column in df.column:
            #     logger.info(f"{column} is having {df[column].isnull().sum()} null values and handling the by using the Median")
            #     df[column] = df[column].fillna(df[column].median())
            num_cols = df.select_dtypes(include=["float64", "int64"]).columns

            imputer = SimpleImputer(strategy="median")
            df[num_cols] = imputer.fit_transform(df[num_cols])
        else:
            logger.info(f" There is no null values in our data set ")
        
        logger.info(" ********** Checking and validating the duplicate valeus *************")

        if df.duplicated().sum()>0:
            logger.info(f" Data set size before dropping the duplciate records  {df.shape}")
            logger.info(f" Duplcate repcords are in our data set {df.duplicated().sum()}")
            df=df.drop_duplicates()
            logger.info(f" Data set size after dropping the duplciate records  {df.shape}")
        else:
            logger.info(f" There is no Duplicate valeus in our data set ")
        logger.info(f" ***************** Checking the Outlier ****************")
        logger.info(' Method 1 : IQR Method')
        def chekcing_iqr_method(df,fea):
            Q1=df[fea].quantile(0.25)
            Q3=df[fea].quantile(0.75)

            IQR=Q3-Q1
            lower=Q1-1.5*IQR
            upper=Q3+1.5*IQR
            outliers=df[(df[fea]<lower) | (df[fea]>upper)]  
            return len(outliers)
        num_cols = df.select_dtypes(include=["float64", "int64"]).columns
        outlier_count = 0
        for col in num_cols:
            #logger.info(f"\n {col} Outlier {chekcing_iqr_method(df,col)}")
            outlier_count = chekcing_iqr_method(df, col)
    
            if outlier_count > 0:
                logger.info(f"\n {col} Outlier {outlier_count}")
        if outlier_count == 0:
            logger.info(f"\n as per the IQR Method,There is no outlier in our data set")
        logger.info(f" Mehtod 2: BOX PLOT ")
        # plt.figure(figsize=(14, 6))
        # sns.boxplot(data=df[num_cols])
        # plt.xticks(rotation=45)
        # plt.title("Outlier Distribution for Numeric Features")
        # plt.show()
        # for col in num_cols:
        #     plt.figure(figsize=(6, 3))   # width, height in inches
        #     sns.boxplot(x=df[col])
        #     plt.title(col)
        #     plt.show()
        logger.info(f" Saving the preprocessing data frame")
        saving_path=Path(self.config.preprocessing_data_path)
        saving_dir=os.path.dirname(saving_path)
        os.makedirs(saving_dir,exist_ok=True)
       # ✅ Save as CSV (or use pickle/parquet if preferred)
        df.to_csv(saving_path, index=False)
        logger.info(f"*************** Encode Categorical Variables *************** ")
        cat_features=df.select_dtypes(include=['object']).columns
        le=LabelEncoder()
        for features in cat_features:
            df[features]=le.fit_transform[df[features]]
        X=df.drop(columns=['Heart_Risk'])
        y=df['Heart_Risk']

        x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=self.config.data_test_size,
                                                       random_state=self.config.data_random_state,
                                                       stratify=y
                                                       )
        
        logger.info(f" Scaling the data set ")
        scaler=StandardScaler()
        x_train_scaled=scaler.fit_transform(x_train)
        x_test_scaled=scaler.fit_transform(x_test)
        # Save scaler
        with open(self.config.preprocessing_data_path, 'wb') as f:
            pickle.dump(scaler, f)

        # logger.info(f"x_train shape: {x_train.shape}")
        # logger.info(f"x_test shape: {x_test.shape}")
        # logger.info(f"y_train shape: {y_train.shape}")
        # logger.info(f"y_test shape: {y_test.shape}")

        return x_train_scaled, x_test_scaled, y_train, y_test
        

        
        
        
        

        




