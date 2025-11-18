import warnings
warnings.filterwarnings('ignore')

import os
import numpy as np
import pandas as pd

DATA_DIR = os.path.join("..", "Data")
ML_DIR = os.path.join(DATA_DIR, "MLInput")

CHS = True
TIME_INTERVAL_DURATION = 180

def getGender(atco):

    if atco in [2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 14.0, 15.0]:

        return 1    # TODO: change to categorical
    else:
        
        return 2

def getAge(atco):

    if atco==1.0:
        return 45
    elif atco==2.0:
        return 27
    elif atco==3.0:
        return 46
    elif atco==4.0:
        return 49
    elif atco==5.0:
        return 56
    elif atco==6.0:
        return 51
    elif atco==7.0:
        return 38
    elif atco==8.0:
        return 46
    elif atco==9.0:
        return 52
    elif atco==10.0:
        return 36
    elif atco==11.0:
        return 44
    elif atco==12.0:
        return 47
    elif atco==13.0:
        return 57
    elif atco==14.0:
        return 46
    elif atco==15.0:
        return 57
    elif atco==16.0:
        return 30
    elif atco==17.0:
        return 48
    else:
        return 53


def getExperience(atco):

    if atco==1.0:
        return 22
    elif atco==2.0:
        return 1
    elif atco==3.0:
        return 22
    elif atco==4.0:
        return 25
    elif atco==5.0:
        return 26
    elif atco==6.0:
        return 28
    elif atco==7.0:
        return 13
    elif atco==8.0:
        return 20
    elif atco==9.0:
        return 13
    elif atco==10.0:
        return 12
    elif atco==11.0:
        return 19
    elif atco==12.0:
        return 22
    elif atco==13.0:
        return 33
    elif atco==14.0:
        return 20
    elif atco==15.0:
        return 30
    elif atco==16.0:
        return 0
    elif atco==17.0:
        return 22
    else:
        return 25


filename = "ML_features_CHS.csv"
    
full_filename = os.path.join(ML_DIR, filename)
    
data_df = pd.read_csv(full_filename, sep=' ')


data_df['Gender'] = data_df.apply(lambda row: getGender(row['ATCO']),
                                  axis=1)
data_df['Age'] = data_df.apply(lambda row: getAge(row['ATCO']),
                                  axis=1)
data_df['Experience'] = data_df.apply(lambda row: getExperience(row['ATCO']),
                                  axis=1)

filename = "ML_features_CHS_gender_age_experience.csv"

full_filename = os.path.join(ML_DIR, filename)
data_df.to_csv(full_filename, sep =" ", header=True, index=False)
