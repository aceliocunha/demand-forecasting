import pandas as pd, numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
def modelos():
    return {'linear':LinearRegression(),
            'floresta':RandomForestRegressor(n_estimators=35,min_samples_leaf=8,n_jobs=2,random_state=42),
            'boosting':HistGradientBoostingRegressor(max_iter=80,early_stopping=False,random_state=42)}
def atributos(d):
    return pd.get_dummies(d[['cd','sku','promo','anterior','anual','media4','sen','cos']],
                          columns=['sku','cd'],dtype=float)
