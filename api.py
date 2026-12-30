import pandas as pd
import numpy as np
import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_headers=["*"],allow_methods=["*"],allow_credentials=True)
modelo=joblib.load('modelo_bandas.joblib')
scaler=joblib.load('scaler.joblib')

df=pd.read_csv('Recomendar_Bandas.csv')

class BandaRequest(BaseModel):
    nome_banda:str




colunas=['decada','peso','velocidade','melodia','energia','vocal_gutural']


@app.post("/recomendar")
def recomendar_bandas(BR:BandaRequest):
    banda=df[df['banda'].str.lower()==BR.nome_banda.lower()]
    if banda.empty:
        return f"Erro {BR.nome_banda} não encontrado na base de dados"

    dados_selecionados=banda[colunas]
    dados_escalados=scaler.transform(dados_selecionados)
    distancia,indice=modelo.kneighbors(dados_escalados)

    recomendacoes=[]

    for i in range(1,len(indice[0])):
        idx=indice[0][i]
        recomendacoes.append({
            "nome_banda":str(df.iloc[idx]['banda']),
            "subgenero":str(df.iloc[idx]['subgenero']),
            "deacada":int(df.iloc[idx]['decada'])
        })

    return {"banda_cosultada":BR.nome_banda,"recomendacoes": recomendacoes}






