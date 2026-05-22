## 🐍 pipeline.py
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# 1. Téléchargement du dataset Kaggle
# Assurez-vous d'avoir configuré votre clé API Kaggle (~/.kaggle/kaggle.json)
# Exemple : dataset "Mall Customers"
os.system("kaggle datasets download -d mall-dataset/mall-customers -p ./data --unzip")

# 2. Charger les données
data = pd.read_csv("./data/Mall_Customers.csv")

# 3. Prétraitement
X = data[['Age','Annual Income (k$)','Spending Score (1-100)']]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. Méthode du coude pour choisir k
inertia = []
K = range(1, 6)
for k in K:
    km = KMeans(n_clusters=k, random_state=42)
    km.fit(X_scaled)
    inertia.append(km.inertia_)

plt.plot(K, inertia, 'bx-')
plt.xlabel('k')
plt.ylabel('Inertia')
plt.title('Méthode du coude')
plt.show()

# 5. Segmentation finale (exemple avec k=3)
kmeans = KMeans(n_clusters=3, random_state=42)
clusters = kmeans.fit_predict(X_scaled)
data['Cluster'] = clusters

# 6. Visualisation
plt.scatter(X_scaled[:,0], X_scaled[:,1], c=clusters, cmap='viridis')
plt.title("Segmentation K-Means")
plt.show()

# 7. Sauvegarde
data.to_csv("segmentation_result.csv", index=False)
print("Résultats sauvegardés dans segmentation_result.csv")
