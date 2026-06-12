
import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline

import pickle

def model_lr_1():
        # Trainingsdaten
        # Lernstunden
        X = np.array([[1], [2], [3], [4], [5]])

        # Punktzahlen
        y = np.array([40, 50, 60, 70, 80])


        # Modell erstellen
        model = LinearRegression()

        # Modell trainieren
        model.fit(X, y)

        # Vorhersage
        val = 8
        input =[val]
        prediction = model.predict([input])

        print("Vorhersage:", prediction[0])
        print("coef or w" , model.coef_)
        print("intercept " , model.intercept_)

        with open("models/simplelr1.bin", "wb") as f:
            pickle.dump(model, f)

########## 2 numeric features ############
def model_lr_2():
    # Trainingsdaten
    # Lernstunden
    X = np.array([[1,2], [2,5], [3,7], [4,6], [5,3] , [3,5] , [5,2]  , [4,6], [5,3] , [3,5] , [5,2]])

    # Punktzahlen
    y = np.array([1, 8, 18, 20, 10 , 12 , 5, 20, 10 , 12 , 5])


    # Modell erstellen
    model = LinearRegression()

    # Modell trainieren
    model.fit(X, y)

    # Vorhersage
    val = 8
    input =[5,3]
    prediction = model.predict([input])

    print("Vorhersage2:", prediction)
    print("coef or w" , model.coef_)
    print("intercept " , model.intercept_)

    with open("models/simplelr2.bin", "wb") as f:
        pickle.dump(model, f)


########## 3 numeric features ############
def model_lr_3():
    # Trainingsdaten
    # Lernstunden
    X = np.array([[1,2,3], [2,5,4], [3,7,4], [4,6,4], [5,3,4] , [3,5,7] , [5,2,5]  , [4,6,5], [5,3,5] , [3,5,4] , [5,2,4]])

    # Punktzahlen
    y = np.array([6, 40, 84, 96, 60 , 105 , 50, 120, 75 , 60 , 40])


    # Modell erstellen
    model = LinearRegression(fit_intercept=False)

    # Modell trainieren
    model.fit(X, y)

    # Vorhersage

    input =[5,3 ,10]
    prediction = model.predict([input])

    print("Vorhersage3:", prediction)
    print("intercept " , model.intercept_)
    print("coef or w" , model.coef_)


    with open("models/simplelr3.bin", "wb") as f:
        pickle.dump(model, f)

########## 1 numeric + 1 text feature ############
def model_lr_4():
    # Trainingsdaten
    X = pd.DataFrame({
        "wohnflaeche": [50, 60, 50, 80, 90],
        "stadtteil": ["Zentrum", "Zentrum", "Vorort", "Vorort", "Zentrum"]
    })

    y = [300000, 350000, 200000, 280000, 500000]

    lr = LinearRegression()
    prep =  ColumnTransformer([
            ("cat", OneHotEncoder(drop="first"), ["stadtteil"])
        ], remainder="passthrough"
        )

    # Modell erstellen
    model = Pipeline([
        ("prep",  prep),
        ("lr", lr)
    ])

    # Modell trainieren
    model.fit(X, y)

    # Vorhersage
    # Training was on dataframe, hence input should be df
    input = pd.DataFrame({
    "wohnflaeche": [90],
    "stadtteil": ["Zentrum"]
    })

    prediction = model.predict(input)

    print("Vorhersage4:", prediction)
    print("intercept " , model.named_steps["lr"].intercept_)
    print("coef or w" , model.named_steps["lr"].coef_)

    with open("models/simplelr4.bin", "wb") as f:
        pickle.dump(model, f)

model_lr_4()