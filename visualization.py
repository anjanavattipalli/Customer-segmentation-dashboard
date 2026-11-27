import matplotlib.pyplot as plt
import streamlit as st
def plot_clusters(data):
  
  st.subheader("Customer Segmentation using K-Means")
  #Create figure
  fig,ax=plt.subplots(figsize=(10,6))
  clusters=sorted(data["Cluster"].unique())
  for c in clusters:
    cluster_data=data[data["Cluster"]==c]
    ax.scatter(cluster_data["Annual Income (k$)"],
               cluster_data["spending Score (1-100)"],
               label=f"cluster{c}",
               s=80,
               alpha=0.7
              )
  
    ax.set_title("Customer Segmentation using K-means",fontsize=16)
    ax.set_xlabel("Annual Income (k$)",fontsize=12)
    ax.set_ylabel("Spending Score (1-100)",fontsize=12)
    ax.legend(title="Customer groups")
    ax.grid(alpha=0.3)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)











    

    
                 
