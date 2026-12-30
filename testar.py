import joblib
import pandas as pd


df=pd.read_csv('Recomendar_Bandas.csv')
modelo=joblib.load('modelo_bandas.joblib')
scaler=joblib.load('scaler.joblib')

colunas=['decada','peso','velocidade','melodia','energia','vocal_gutural']

def recomendar_banda(nome_banda):
    bandas=df[df['banda'].str.lower()==nome_banda.lower()]
    if bandas.empty:
        return f"A banda {nome_banda} não foi encontrada."

    dados_bandas=bandas[colunas]
    banda_scalada=scaler.transform(dados_bandas)
    distancia,indicie=modelo.kneighbors(banda_scalada)

    for i in range(1,len(distancia[0])):
        idx=indicie[0][i]
        nome=df.iloc[idx]['banda']
        subgenero=df.iloc[idx]['subgenero']
        decada=df.iloc[idx]['decada']
        print(f" A banda {nome_banda} se parece com {nome} - {subgenero} - {decada} ")



recomendar_banda('Metallica')

