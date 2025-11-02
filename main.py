import streamlit as st
from streamlit.runtime.uploaded_file_manager import UploadedFile
from streamlit_option_menu import option_menu
import upload_file,referral_info,demography,activitylog_info,success_failur_info
import plotly.express as px
import pandas as pd
import os
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Data Analytics Tool",page_icon="📈",layout="wide")
st.subheader("📊 Data Analytics",)
class MultiApp:

    def __init__(self):
        self.apps = []

    def add_app(self, title, func):

        self.apps.append({
            "title": title,
            "function": func
        })

    def run():
        # app = st.sidebar(
        with st.sidebar:        
            app = option_menu(
                menu_title='Select The Option',
                options=['upload_file','referral_info','demography','activitylog_info','success_failur_info'],
                icons=['➡️','➡️','➡️','➡️','➡️'],
                menu_icon='chat-text-fill',
                default_index=1,
                styles={
                    "container": {"padding": "3!important","background-color":'black'},
        "icon": {"color": "white", "font-size": "10px"}, 
        "nav-link": {"color":"white","font-size": "18px", "text-align": "left", "margin":"0px", "--hover-color": "gray"},
        "nav-link-selected": {"background-color": "Blue"},}
                
                )

        
        if app == "upload_file":
            upload_file.app() 
        if app == "referral_info":
            referral_info.app()
        if app == "demography":
            demography.app()    
        if app == "activitylog_info":
            activitylog_info.app()        
        if app == 'success_failur_info':
            success_failur_info.app()
        st.header("5. User's Education Level Analysis")

        df5=data.groupby(["Education Level","Gender"]).size().rename("count").reset_index()
        st.write(df5)
        fig5=px.histogram(df5,x="Education Level",y="count",color="Education Level",title="Education Level plot")
        st.plotly_chart(fig5,use_container_width=True)
             
             
    run()            