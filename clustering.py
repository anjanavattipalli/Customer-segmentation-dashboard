import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
def perform_clustering(data,n_clusters=5):
  features=data[["Annual Income (k$)","Spending Score (1-100)"]]
  scaler=StandardScaler()
  scaled_data=scaler.fit_transform(features)
  model=KMeans(n_clusters=n_clusters,random_state=28,n_init=10)
  data=data.copy()
  data["Cluster"]=model.fit_predict(scaled_data)
  return data,scaler,model
  
