import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv("ToyotaCorolla.csv")
sns.heatmap(data[["Price","KM","Doors", "Weight"]].corr(),cmap='jet',annot=True)
plt.show()


git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/darshan327/ML-LAB-.git
git push -u origin main