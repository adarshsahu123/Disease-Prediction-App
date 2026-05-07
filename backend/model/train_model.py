# This file is made for train the model
from sklearn.pipeline import Pipeline
from data.load__data import load_data
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
df = load_data()

def train_model(df):

    # split data into x and y 
    X = df.drop(["diabetes"],axis = 1)
    y = df["diabetes"]

    # divide data into num and cat

    numerical_col = X.select_dtypes(include = ["number"]).columns
    categorical_col = X.select_dtypes(include = ["object","category"]).columns

    # pipeline for numerical data

    num_pipeline = Pipeline(
        steps =[
            ("imputer",SimpleImputer(strategy= "median")),
            ("scale",StandardScaler())
        ]
    )

    cat_pipeline = Pipeline(
        steps = [
            ("imputer",SimpleImputer(strategy="most_frequent")),
            ("encoding",OneHotEncoder(handle_unknown= "ignore"))
        ]
    )

    preprocessor = ColumnTransformer(
        transformers = [
            ("num",num_pipeline,numerical_col),
            ("cat",cat_pipeline,categorical_col)
        ]
    )

    model_pipeline = Pipeline(
        steps= [
            ("preprocessing",preprocessor),
            ("model",RandomForestClassifier())
        ]
    )
    # split data into 20 and 80 percentage
    X_train, X_test , y_train , y_test = train_test_split(X,y,test_size=0.2,random_state=1)

    # fit model
    model_pipeline.fit(X_train,y_train)

    return model_pipeline