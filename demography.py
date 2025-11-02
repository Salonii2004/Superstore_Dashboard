import pandas as pd
import streamlit as st
import plotly.express as px

# import plotly.plotly as py
import plotly.graph_objs as go

import chart_studio.plotly as py
import chart_studio.tools as tls
# from pygments.lexers import go

st.title("Demographics")

# st.set_page_config(page_title="..........",layout="wide")

def app():
    st.write("")

    data1=pd.read_csv('social2.csv',encoding="ISO-8859-1")
    # st.dataframe(data1)
    gender1=data1["Gender"]

    male1,female1,other1=0,0,0

    for i in gender1:
        if i == 'Male':
            male1=male1+1
        elif i == 'Female':
            female1=female1+1
        else:
            other1=other1+1

    # st.write(male1)

    colors=['']
    data={'gender':['male','female','other'],
        'number':[male1,female1,other1]}
    df1=pd.DataFrame(data)
    fig=px.pie(df1,names='gender',values='number',title="Gender Analysis")
    st.plotly_chart(fig,use_container_width=True)

    age=data1["Age"]
    # st.dataframe(data1["Age"])

    twenty = 0
    fourty = 0
    sixty = 0
    eighty = 0
    hundred = 0

    for j in age:
        if j<=20:
            twenty=twenty+1
        elif (j>20 and j<=40):
            fourty=fourty+1
        elif (j>40 and j<=60):
            sixty=sixty+1
        elif (j>60 and j<=80):
            eighty=eighty+1
        else:
            hundred=hundred+1
    #st.write(twenty)

    # The age groups
    labels = ["below 20", "21 - 40", "41 - 60", "61 - 80", "above 80"]



    import numpy as np

    male_population = np.array([80,60,80,100,30])
    female_population = np.array([40,60,50,30,70])

    y = list(range(0, 100, 10))

    # from dash import Dash, dcc, html

    layout = go.Layout(yaxis=go.layout.YAxis(title='Age'),
                    xaxis=go.layout.XAxis(
                        range=[-11000,11000],
                        tickvals=[-100,-80,-60,-40,-20, 0, 20, 40, 60, 80, 100],
                        ticktext=[1000, 700, 300, 0, 300, 700, 1000],
                        title='Number'),
                    barmode='overlay',
                    bargap=0.1)

    data = [go.Bar(y=y,
                x=male_population,
                orientation='h',
                name='Men',
                hoverinfo='x',
                marker=dict(color='powderblue')
                ),
            go.Bar(y=y,
                x=female_population,
                orientation='h',
                name='Women',
                text=-1 * female_population.astype('int'),
                hoverinfo='text',
                marker=dict(color='seagreen')
                )]

    py.iplot(dict(data=data, layout=layout))