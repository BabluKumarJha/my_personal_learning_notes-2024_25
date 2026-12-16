import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import AgglomerativeClustering
from sklearn.preprocessing import StandardScaler

np.random.seed(42)
data = pd.DataFrame({'Age': np.random.randint(18,65,100),"Income": np.random.randint(30000,100000,100),
                     "SpendingScore": np.random.randint(1,100,100)})

scaler = StandardScaler() # for standardization
scaled_data = scaler.fit_transform(data)

clustering = AgglomerativeClustering(n_clusters=3, metric = 'euclidean', linkage = 'ward')
# ward is the method to add two varience.
# clustering = AgglomerativeClustering(n_clusters=3, affinity='euclidean', linkage = 'ward')
#affinit is changed into metric

data['Cluster']= clustering.fit_predict(scaled_data)

plt.scatter(data['Income'],data['SpendingScore'],c=data['Cluster'],cmap='gist_rainbow')
plt.xlabel('Income')
plt.ylabel('Spending Score')
plt.title('Customer Segmentation')
plt.show()

new_customer = pd.DataFrame({"Age": [30],"Income":[50000],"SpendingScore": [70]})
scaled_new_customer = scaler.transform(new_customer)
predicted_cluster =clustering.fit_predict(scaled_new_customer)
print(f"The new customer predicted cluster is : {predicted_cluster[0]}")
