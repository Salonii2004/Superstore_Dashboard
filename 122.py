import streamlit as st
import plotly.express as px
import pandas as pd
import os
import warnings
warnings.filterwarnings('ignore')
def app():
    st.write("Referral Information")
    fl = st.file_uploader(":file_folder: Upload a file",type=(["csv","txt","xlsx","xls"]))
    if fl is not None:
        filename = fl.name
        st.write(filename)
        df = pd.read_csv(filename, encoding = "ISO-8859-1")
    else:
        os.chdir(r"C:\Users\HP\pythonn")
        df = pd.read_csv("social1.csv", encoding = "ISO-8859-1")