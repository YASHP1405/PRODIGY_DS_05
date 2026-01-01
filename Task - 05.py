import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv("Road Accident Data.csv")

# View data
df.head()

# Convert date & time
df['Accident_Date'] = pd.to_datetime(df['Accident_Date'])

# Extract time features
df['Hour'] = pd.to_datetime(df['Time'], format='%H:%M').dt.hour
df['Day'] = df['Accident_Date'].dt.day_name()
df['Month'] = df['Accident_Date'].dt.month

plt.figure(figsize=(10,5))
sns.countplot(x='Hour', data=df)
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.show()