import streamlit as st
import pandas as pd
from clustering import perform_clustering
from visualization import create_cluster_plot
st.set_page_config(page_title="Customer Segmentation Dashboard",layout="wide")
st.title("Customer Segmentation and Persona Dashboard")
st.write("Analyze customer groups based on annual income and spending score using k-means clustering")
st.sidebar.header("Dashboard Controls")
uploaded_file=st.sidebar.file_uploader("upload customer csv",type=["csv"])
if uploaded_file is not None:
  data=pd.read_csv(uploaded_file)
else:
  try:
    data=pd.read_csv("customers.csv")
  except FileNotFoundError:
    st.error("customers.csv file not found!")
    st.stop()
required_columns=["Annual Income (k$)","Spending Score (1-100)"]
for col in required_columns:
  data[col]=pd.to_numeric(data[col],errors="coerce")
  data=data.dropna(subset=required_columns),reset_index(drop=True)
  n_clusters=st.sidebar.slider("Number of Customer Groups",min_value=2,max_value=min(10,len(data)),value=min(5,len(data)))
clustered_data=perform_clustering(data,n_clusters)
st.subheader("Customer Overview")
col1,col2,col3=st.columns(3)
col1.metric("Total Customers",len(clustered_data))
col2.metric("Customer Groups",n_clusters)
col3.metric("Average spending score",round(data["Spending Score (1-100)"].mean(),2))
st.divider()
st.subheader("Customer group details")
for cluster in sorted(clustered_data["cluster"].unique()):
  group=clustered_data[clustered_data["Cluster"] == cluster]
  with st.expander(f"Cluster{cluster}
