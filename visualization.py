import matplotlib.pyplot as plt
import streamlit as st
def plot_clusters(customers):
  """Visualize customer segments using matplotlib
  and disply the graph using streamlit."""
  st.subheader("Customer Segmentation using K-Means")
  #Create figure
  fig,ax=plt.subplots(figsize=(10,6))
  
  #get unique cluster numbers
  clusters=sorted(data["Cluster"].unique())
  
  #Plot each cluster 
  for cluster in clusters:
    cluster_data=data[data["Cluster"]==cluster]
    ax.scatter(cluster_data["Annual Income(k$)"],
               cluster_data["spending Score(1-100)"],
               label=f"cluster{cluster}",
               s=80,
               alpha=0.7
              )
    #Add title
    ax.set_title("Customer Segmentation usin K-mens",fontsize=16)
    #Add axis labels
    ax.set_xlabel("Annul Income(k$)",fontsize=12)
    ax.set_ylabel("Spending Score(1-100)",fontsize=12)
    #Add legend
    ax.legend(title="Customer groups")
    #Add Grid
    ax.grid(alpha=0.3)
    plt.tight_layout()
    #Disply graph in streamlit
    st.pyplot(fig)
    plt.close(fig)











    

    
                 
