# This file will be show to load data 
import os
import pandas as pd

def load_data():

    file_path = os.path.join("data","disease_data.csv")

    df = pd.read_csv(file_path)

    return df


