# -*- coding: utf-8 -*-
"""
Created on Thu Jul 31 22:40:28 2025

@author: Strix
"""


# !pip install --upgrade --force-reinstall numpy pandas



import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# 1. Matriz original (usa proporciones, no %)
# ---------------------------------------------------------------------
df = {
    "cohorte": ["P1", "P2", "P3", "P4", "P5"],
    "M1": [0.50, 0.54, 0.48, 0.52, 0.51],
    "M2": [0.35, 0.32, 0.33, 0.37, np.nan],
    "M3": [0.10, 0.12, 0.11, np.nan, np.nan],
    "M4": [0.025, 0.01, np.nan, np.nan, np.nan],
    "M5": [0.025, np.nan, np.nan, np.nan, np.nan]
}
df = pd.DataFrame(df)

# Se retira la(s) variable(s) que no se analizaran 

data = df.drop(["cohorte"], axis=1)

# ---------------------------------------------------------------------
# 2. Se comienza el proceso para poder mover a lo largo de la matriz
# ---------------------------------------------------------------------

cols_name = data.columns.tolist()

fil_tam = data.shape[1]

# Se crea la matriz S[i,j]
data_S = pd.DataFrame(index=range(0,fil_tam))

data_S =  data_S.assign(M0 = 1) 

for col in range(0,len(cols_name)):
    data_S[cols_name[col]] = data_S.iloc[:,col] -  data.iloc[:,col]


# Se toma el ultimo valor
vec_datS_aux  = data_S.iloc[:,:-1].apply(lambda col: col.loc[col.last_valid_index()] )

vec_datS_aux.M0 = 0

# Se crea la matriz de riezgo, con el riesgo
mat_riesg = data_S.iloc[:,:-1].sum() - vec_datS_aux
mat_riesg = mat_riesg.to_frame(name =  "n_j").reset_index(drop = True)

# Poblacion expuesta al riesgo
mat_riesg["d_j"] = data.sum().reset_index(drop =True)

# calcula hazrd
mat_riesg = mat_riesg.assign(h_j =  mat_riesg.d_j / mat_riesg.n_j)


data_S_tot = data_S 
data_tot = data




for col in range(0,len(cols_name)):
    data_tot[cols_name[col]] = np.where(data_tot[cols_name[col]].isnull(), 
                                        data_S_tot[cols_name[col-1]]*mat_riesg.h_j[col], 
                                        data_tot[cols_name[col]]
                                        )
    
    data_S_tot[cols_name[col]] = np.where( data_S_tot[cols_name[col]].isnull(),
                                          data_S_tot[cols_name[col-1]]-data_tot[cols_name[col]],
                                          data_S_tot[cols_name[col]]
                                          ) 
    
    
    
    



    










