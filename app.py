
import streamlit as st
import pandas as pd
from clustering import perform_clustering
from visualization import create_cluster_pl
st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    layout="wide"
)

st.title("Customer Segmentation & Persona Dashboard")

st.write(
    "Explore customer groups based on annual income "
    "and spending score using K-Means clustering."
)
st.sidebar.header("Customer Details")

input_method = st.sidebar.radio(
    "Choose how to provide customer information:",
    ["Upload CSV File", "Enter Details Using Sliders"]
)
income_col = "Annual Income (k$)"
spending_col = "Spending Score (1-100)"

required_columns = [income_col, spending_col]
def prepare_data(data):

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        st.error(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )
        st.stop()

    data = data.copy()

    for col in required_columns:
        data[col] = pd.to_numeric(
            data[col],
            errors="coerce"
        )

    data = data.dropna(
        subset=required_columns
    ).reset_index(drop=True)

    if len(data) < 5:
        st.error(
            "At least 5 valid customer records are required "
            "to create 5 groups."
        )
        st.stop()

    return 
# OPTION 1: CSV FILE

if input_method == "Upload CSV File":

    st.subheader("Upload Customer Dataset")

    uploaded_file = st.file_uploader(
        "Choose your customer CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        data = pd.read_csv(uploaded_file)

        data = prepare_data(data)

        # Perform clustering into 5 groups
        clustered_data, scaler, model = perform_clustering(
            data,
            n_clusters=5
        )

        st.success("Customer segmentation completed!")

        # Customer overview
        st.subheader("Customer Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Customers",
            len(clustered_data)
        )

        col2.metric(
            "Customer Groups",
            5
        )

        col3.metric(
            "Average Spending Score",
            round(data[spending_col].mean(), 2)
        )

        st.divider()

        # Display graph using visualization.py
        st.subheader("Customer Segmentation Graph")

        create_cluster_plot(clustered_data)

        # Display cluster details
        st.subheader("Customer Group Details")

        for cluster in range(5):

            group = clustered_data[
                clustered_data["Cluster"] == cluster
            ]

            with st.expander(f"Cluster {cluster}"):

                st.write(
                    "Number of Customers:",
                    len(group)
                )

                st.write(
                    "Average Annual Income:",
                    round(group[income_col].mean(), 2)
                )

                st.write(
                    "Average Spending Score:",
                    round(group[spending_col].mean(), 2)
                )

        # Display dataset
        st.subheader("Customer Records")

        st.dataframe(
            clustered_data,
            use_container_width=True
        )

    else:
        st.info("Please upload a CSV file to begin segmentation.")

#option 2 sliders

else:

    st.subheader("Enter Customer Details")

    st.write(
        "Adjust the sliders to enter a customer's "
        "annual income and spending score."
    )

    # Load reference dataset
    try:
        data = pd.read_csv("customers.csv")

    except FileNotFoundError:
        st.error(
            "customers.csv is required as the reference "
            "dataset for slider-based predictions."
        )
        st.stop()

    data = prepare_data(data)

    # Train K-Means on reference dataset
    clustered_data, scaler, model = perform_clustering(
        data,
        n_clusters=5
    )

    # Income slider
    income = st.slider(
        "Annual Income (k$)",
        min_value=float(data[income_col].min()),
        max_value=float(data[income_col].max()),
        value=float(data[income_col].median())
    )

    # Spending score slider
    spending = st.slider(
        "Spending Score (1-100)",
        min_value=float(data[spending_col].min()),
        max_value=float(data[spending_col].max()),
        value=float(data[spending_col].median())
    )

    # Predict customer group
    new_customer = pd.DataFrame(
        [[income, spending]],
        columns=required_columns
    )

    scaled_customer = scaler.transform(new_customer)

    predicted_cluster = model.predict(
        scaled_customer
    )[0]

    st.divider()

    st.subheader("Customer Segmentation Result")

    col1, col2 = st.columns(2)

    col1.metric(
        "Annual Income",
        f"{income:.1f} k$"
    )

    col2.metric(
        "Spending Score",
        f"{spending:.1f}"
    )

    st.success(
        f"This customer belongs to Cluster {predicted_cluster}."
    )

    # Display reference customer groups
    st.subheader("Customer Groups")

    create_cluster_plot(clustered_data)

    # Show the selected cluster's average details
    selected_group = clustered_data[
        clustered_data["Cluster"] == predicted_cluster
    ]

    st.write("**Characteristics of this customer group:**")

    st.write(
        "Average Annual Income:",
        round(selected_group[income_col].mean(), 2)
    )

    st.write(
        "Average Spending Score:",
        round(selected_group[spending_col].mean(), 2)
    )


# Footer
st.divider()

st.caption(
    "Customer Segmentation Dashboard | "
    "K-Means Clustering with 5 Customer Groups"
)

