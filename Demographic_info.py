import pandas as pd
import streamlit as st
import plotly.express as px
import matplotlib.pyplot as plt
from matplotlib import style
import numpy as np
from geopy.geocoders import Nominatim
geolocator = Nominatim(user_agent="geoapiExercises")


# st.set_page_config(page_title="..........",layout="wide")

def app():
    st.title("Demographics")
    st.write("")




    # 1---------------------------------------------------------------------------------------------------------------




    data = pd.read_csv('social2.csv', encoding="ISO-8859-1")

    st.header("1. Gender")

    # st.dataframe(data1)
    # gender1 = data1["Gender"]
    data1 = data.groupby(data['Gender']).size().rename("count").reset_index()
    # st.write(data2)
    # st.write(male1)

    colors = ['lightcoral', 'lightblue', 'lightgreen']

    df1 = pd.DataFrame(data1)
    fig1 = px.pie(df1, names='Gender', values='count', title="Gender Analysis")
    st.plotly_chart(fig1, use_container_width=True)




    # 2----------------------------------------------------------------------------------------------------------------



    st.header("2. Age distribution")

    age_ranges = ['20-25', '26-30', '31-35', '36-40', '41-45', '46-50', '51-55', '56-60', '61-65']
    age_range_colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#d62728', '#9467bd', '#8c564b',
                        '#e377c2']

    bins = [20, 25, 30, 35, 40, 45, 50, 55, 60, 65]
    labels = age_ranges

    # Create a new column in the DataFrame to map ages to age ranges
    data['Age Range'] = pd.cut(data['Age'], bins=bins, labels=labels)


    # Create a bar chart using Plotly Express with legend and colored bars
    fig2 = px.histogram(data_frame=data, x='Age Range', color='Age Range',height=600,title="Age Analysis",
                        labels={'Age Range': 'Age Range', 'Count': 'number of employees'}, color_discrete_sequence=age_range_colors)
    fig2.update_yaxes(title_text="Number of Employees")

    st.plotly_chart(fig2,use_container_width=True)





    # 3---------------------------------------------------------------------------------------------------------------


    st.header("3. Gender Wise Age Analysis")

    # age = data["Age"]
    #
    # data3 = data.groupby(["Age", "Gender"]).size().rename("count").reset_index()
    # # st.write(data2)
    #
    # fig3 = px.bar(data3, x="Age", y="count", color='Gender', orientation="v", barmode='group', width=1000, height=600,labels={'Age':'Age Range','count':'number of employees'},
    #               color_discrete_map={'Male': 'white', 'Female': 'red', 'Other': 'yellow'},title="Agewise Analysis with gender")
    #
    # st.plotly_chart(fig3, use_container_width=True)

    age = data["Age"]

    data3 = data.groupby(["Age", "Gender"]).size().rename("count").reset_index()
    # st.write(data2)

    fig3 = px.line(data3, x="Age", y="count", color='Gender', orientation="v", width=1000, height=600,
                   labels={'Age': 'Age Range', 'count': 'number of employees'},
                   color_discrete_map={'Male': 'white', 'Female': 'red', 'Other': 'yellow'},
                   title="Agewise Analysis with gender")

    st.plotly_chart(fig3, use_container_width=True)


    # 4-----------------------------------------------------------------------------------------------------------------


    st.header("4. User's Experience")


    # 5-----------------------------------------------------------------------------------------------------------------

    st.header("5. User's Education Level Analysis")

    df5=data.groupby(["Education Level","Gender"]).size().rename("count").reset_index()
    st.write(df5)
    c1,c2,c3=st.columns([1,1,2])
    male_df = df5[df5['Gender'] == 'Male']
    female_df = df5[df5['Gender'] == 'Female']
    other_df = df5[df5['Gender'] == 'Other']
    st.write(male_df)
    with c1:
        fig6=px.pie(male_df,height=350,width=350,names="Education Level",values="count",title="Male Education Level Analysis")
        fig6.update_traces(showlegend=False)
        st.plotly_chart(fig6,use_container_width=True)
    with c2:
        fig7 = px.pie(female_df,height=350,width=350,names="Education Level", values="count",title="Female Education Level Analysis")
        fig7.update_traces(showlegend=False)
        st.plotly_chart(fig7,use_container_width=True)
    with c3:
        fig8 = px.pie(other_df,height=350,width=350, names="Education Level", values="count",title="Other Education Level Analysis")
        st.plotly_chart(fig8,use_container_width=True)
    fig5=px.histogram(df5,x="Education Level",y="count",color="Education Level",title="Education Level plot")
    st.plotly_chart(fig5,use_container_width=True)

    # data4=data["Country Name"]
    # st.write(data4)
    # location = geolocator.geocode('India')
    # st.write(location)
    # df4=pd.DataFrame(location)
    # st.map(df4, size=20, color='#0044ff')





# st.dataframe(data1)
    # gender1 = data1["Gender"]
    #
    # male1, female1, other1 = 0, 0, 0
    #
    # for i in gender1:
    #     if i == 'Male':
    #         male1 = male1 + 1
    #     elif i == 'Female':
    #         female1 = female1 + 1
    #     else:
    #         other1 = other1 + 1
    #
    # # st.write(male1)
    #
    # colors = ['lightcoral', 'lightblue', 'lightgreen']
    # data = {'gender': ['male', 'female', 'other'],
    #         'number': [male1, female1, other1]}
    # df1 = pd.DataFrame(data)
    # fig = px.pie(df1, names='gender', values='number', title="Gender Analysis")
    # st.plotly_chart(fig, use_container_width=True)



# st.dataframe(data1["Age"])

# twenty = 0
# fourty = 0
# sixty = 0
# eighty = 0
# hundred = 0
#
# for j in age:
#     if j<=20:
#         twenty=twenty+1
#     elif (j>20 and j<=40):
#         fourty=fourty+1
#     elif (j>40 and j<=60):
#         sixty=sixty+1
#     elif (j>60 and j<=80):
#         eighty=eighty+1
#     else:
#         hundred=hundred+1
#st.write(twenty)


# style.use('ggplot')
# plt.figure(figsize=(15,10))
# barWidth=0.2
#
# plt.bar(label,male_population,color='royalblue',width=barWidth,label='male')
# plt.bar(label+0.2,female_population,color='red',width=barWidth,label='female')
# plt.bar(label+0.4,other_population,color='purple',width=barWidth,label='other')
#
# plt.xlabel('age range')
# plt.ylabel('population')







data1 = pd.read_csv('social2.csv')
ages = data1['Age']