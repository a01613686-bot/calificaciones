import numpy as np
import streamlit as st
import pandas as pd

st.write(''' # Predicción Calificacion  ''')
st.image("calificacion.jpeg", caption="Predicción Calificacion.")

st.header('Datos')

def user_input_features():
  # Entrada
  Horasdesueño = st.number_input('Horas de sueño:', min_value=0, max_value=100, value = 0, step = 1)
  Cuantoporcentajedeasistencia = st.number_input('Cuanto porcentaje de asistencia:',  min_value=0, max_value=1, value = 0, step = 1)
  Tiempodeestudio = st.number_input('Tiempo de estudio:', min_value=0, max_value=230, value = 0, step = 1)
  Calificacionexamenpasado = st.number_input('Calificacion examen pasado:', min_value=0, max_value=140, value = 0, step = 1)
  

  user_input_data = {'Horasdesueño': Horasdesueño,
                      'Cuantoporcentajedeasistencia': Cuantoporcentajedeasistencia,
                      'Tiempodeestudio': Tiempodeestudio
                    
                     }

  features = pd.DataFrame(user_input_data, index=[0])

  return features

df = user_input_features()
prediccion=0
datos =  pd.read_csv('student_exam_scores (1).csv', encoding='latin-1')
X = datos.drop(columns='exam_score')
y = datos['exam_score']

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=0)
LR = LinearRegression()
LR.fit(X_train,y_train)

b1 = LR.coef_
b0 = LR.intercept_
peso = b0 + b1[0]*4.5 + b1[1]*5.8 + b1[2]*0.75 + b1[3]*86
print("La calificacion será: \n", peso)

st.subheader('Calculo de calificación')
st.write('La calificacion de la persona es:  ', prediccion)
