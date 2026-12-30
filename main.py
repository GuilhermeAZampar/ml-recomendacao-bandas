import pandas as pd
import joblib
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors



df=pd.read_csv('Recomendar_Bandas.csv')
colunas=['decada','peso','velocidade','melodia','energia','vocal_gutural']
X=df[colunas]
scaler = StandardScaler()
X_scaler=scaler.fit_transform(X)
modelo=NearestNeighbors(n_neighbors=11,metric='cosine')
modelo.fit(X_scaler)

joblib.dump(modelo,'modelo_bandas.joblib')
joblib.dump(scaler,'scaler.joblib')
