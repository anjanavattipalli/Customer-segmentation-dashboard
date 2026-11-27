import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
data=pd.read_csv("customers.csv")
features=data[["Annual Income (k$)","Spending Score (1-100)"]]
scaler=StandardScaler()
scaled_data=scaler.fit_transform(features)
model=KMeans(n_clusters=5,random_state=28,n_init=10)
data["cluster"]=model.fit_predict(scaled_data)
  
