import pickle
import numpy as np
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel,Field
from modelos import atributos
app=FastAPI()
with open('dados/modelo.pkl','rb') as f:
    modelo,cols=pickle.load(f)

class Pedido(BaseModel):
    sku:int=Field(ge=0,lt=50)
    cd:int=Field(ge=0,lt=5)
    sem:int=Field(ge=52)
    promo:int=Field(ge=0,le=1)
    anterior:float=Field(ge=0)
    media4:float=Field(ge=0)
    anual:float=Field(ge=0)

@app.post('/prever')
def prever(p:Pedido):
    d=pd.DataFrame([p.model_dump()])
    d['sen']=np.sin(2*np.pi*d['sem']/52)
    d['cos']=np.cos(2*np.pi*d['sem']/52)
    x=atributos(d).reindex(columns=cols,fill_value=0)
    return {'caixas':max(0.,float(modelo.predict(x)[0]))}
