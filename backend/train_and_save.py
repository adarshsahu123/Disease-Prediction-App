# train and save the data

from data.load__data import load_data
from model.train_model import train_model
import pandas as  pd
import joblib


def train_and_save():
    # load data 
    df = load_data()

    # Train data
    model = train_model(df)

    joblib.dump(model, "random_forest_disease.pkl")
    print("file successfully saved")



if __name__ == "__main__":
    train_and_save()