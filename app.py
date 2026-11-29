
import streamlit as st
import pandas as pd
import os
import io

from clustering import perform_clustering
from visualization import create_cluster_plot


# Page configuration
st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    layout="wide"
)
# Dashboard title
st.title("Customer Segmentation & Persona Dashboard") 
st.write(
    "Explore customer groups based on annual income "
    "and spending score using K-Means clustering."
)
# Sidebar
st.sidebar.header("Customer Details")
# Upload CSV
uploaded_file = st.sidebar.file_uploader(
    "Upload customer CSV file",
    type=["csv"]
)
# Load the uploaded CSV or the GitHub reference dataset
data = None
try:
    if uploaded_file is not None:
        data = pd.read_csv(io.BytesIO(uploaded_file.getvalue()))

    elif os.path.exists("customers.csv"):
        data = pd.read_csv("customers.csv")
except Exception as e:
    st.error(f"Unable to read the CSV file: {e}")
# Select input method
input_method = st.sidebar.radio(
    "Choose Input Method",
    ["Upload CSV", "Enter Customer Details"]
)
# Required dataset columns
required_columns = [
    "Annual Income (k$)",
    "Spending Score (1-100)"
]
if data is not None:

    if not all(col in data.columns for col in required_columns):
        st.error(
            "CSV must contain Annual Income (k$) "
            "and Spending Score (1-100) columns."
        )

        st.stop()
        #using uploaded csv file

if input_method == "Upload CSV":

    st.header("Customer Segmentation")

    if data is None:
        st.info(
            "Please upload a customer CSV file "
            "or add customers.csv to the project folder."
        )

    else:
        clustered_data, scaler, model = perform_clustering(
            data,
            n_clusters=5
        )

        st.success("Customer segmentation completed!")
        st.write("cluster 0 - Low income Low spending")
        st.write("Cluster 1- Low income high spending ")
        st.write("Cluster 2-Average Income, Average Spending")
        st.write("Cluster 3- High Income Low Spending")
        st.write("Cluster 4-High income High spending")

        create_cluster_plot(clustered_data)

        st.subheader("Segmented Customer Data")
        st.dataframe(clustered_data)

elif input_method == "Enter Customer Details":
    st.header("Enter Customer Details")
    st.write(
        "Adjust the sliders to enter a customer's "
        "annual income and spending score."
    )
    if data is None:
        st.error(
            "Please upload a reference CSV dataset "
            "to perform slider-based predictions."
        )
    else:
        # Train the model using the reference dataset
        clustered_data, scaler, model = perform_clustering(
            data,
            n_clusters=5
        )
        # Customer input sliders
        income = st.slider(
            "Annual Income (k$)",
            min_value=0,
            max_value=200,
            value=50
        )
        spending = st.slider(
            "Spending Score (1-100)",
            min_value=1,
            max_value=100,
            value=50
        )
        if st.button("Predict Customer Group"):
            # Create a DataFrame for the new customer
            new_customer = pd.DataFrame({
                "Annual Income (k$)": [income],
                "Spending Score (1-100)": [spending]
            })
            # Scale the new customer data
            scaled_customer = scaler.transform(new_customer)
            # Predict the cluster
            predicted_cluster = model.predict(
                scaled_customer
            )[0]
            st.success(
                f"This customer belongs to Cluster {predicted_cluster}!"
            )
            st.write("Customer Details:")
            st.write(f"Annual Income: {income} k$")
            st.write(f"Spending Score: {spending}")
            st.subheader("Customer Segmentation Plot")
            create_cluster_plot(clustered_data)


