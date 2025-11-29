from google.colab import drive
drive.mount('/content/drive')
# Click the authentication link, choose your account, copy the code back into the input box.
!ls "/content/drive/My Drive/task 5"

import pandas as pd

file_path = "/content/drive/My Drive/task 5/US_Accidents.csv"

print("Creating sample dataset (200,000 rows)... Please wait...")

df_sample = pd.read_csv(file_path, nrows=200000, low_memory=False)
df_sample.to_csv("accidents_sample.csv", index=False)

print("Sample created successfully!")
df_sample.head()
import pandas as pd

# Load created sample
df = pd.read_csv("accidents_sample.csv")

print("Dataset Loaded Successfully\n")

# ---- 1. View First Rows ----
print("Sample rows:")
display(df.head())

# ---- 2. Check rows, columns, data types ----
print("\nDataset Structure:")
print(df.info())

# ---- 3. Summary statistics ----
print("\nStatistical Summary:")
display(df.describe(include='all'))

# ---- 4. Count Missing Values ----
print("\nMissing Values per Column:")
missing = df.isnull().sum().sort_values(ascending=False)
display(missing)

# ---- 5. Drop Columns with Too Many Missing Values (>50%) ----
threshold = 0.5 * len(df)  # 50%
cols_to_drop = missing[missing > threshold].index
df.drop(columns=cols_to_drop, inplace=True)

print("\nDropped Columns (too many nulls):")
print(list(cols_to_drop))

# ---- 6. Drop Duplicate Records ----
duplicates = df.duplicated().sum()
df.drop_duplicates(inplace=True)

print(f"\nRemoved {duplicates} duplicate rows")

# ---- 7. Final Shape ----
print("\nFinal Dataset Shape:", df.shape)

# Save cleaned version
df.to_csv("accidents_cleaned.csv", index=False)
print("\nSaved cleaned dataset as accidents_cleaned.csv")

import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("accidents_cleaned.csv")

print("Starting Exploratory Data Analysis...\n")

# ---- 1. Accident Severity Count ----
severity_counts = df['Severity'].value_counts().sort_index()
plt.figure(figsize=(6,4))
severity_counts.plot(kind='bar')
plt.title("Accident Severity Distribution")
plt.xlabel("Severity Level")
plt.ylabel("Count")
plt.show()

print("Severity Plot Completed\n")

# ---- 2. Accidents by State ----
if 'State' in df.columns:
    state_counts = df['State'].value_counts().head(10)
    plt.figure(figsize=(8,5))
    state_counts.plot(kind='bar')
    plt.title("Top 10 States With Highest Accidents")
    plt.xlabel("State")
    plt.ylabel("Total Accidents")
    plt.show()
    print("State-wise Chart Completed\n")
else:
    print("'State' column not found!\n")

# ---- 3. Accidents by Weather Condition ----
if 'Weather_Condition' in df.columns:
    weather_counts = df['Weather_Condition'].value_counts().head(10)
    plt.figure(figsize=(10,5))
    weather_counts.plot(kind='bar')
    plt.title("Top 10 Weather Conditions During Accidents")
    plt.xlabel("Weather Type")
    plt.ylabel("Accident Count")
    plt.xticks(rotation=45)
    plt.show()
    print("Weather Chart Completed\n")
else:
    print("'Weather_Condition' column not found!\n")

# ---- 4. Convert Date column & Analyze Time ----
if 'Start_Time' in df.columns:
    df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
    df['Hour'] = df['Start_Time'].dt.hour

    hourly_counts = df['Hour'].value_counts().sort_index()
    plt.figure(figsize=(10,5))
    hourly_counts.plot(kind='line')
    plt.title("Accidents by Hour of Day")
    plt.xlabel("Hour (0 = Midnight)")
    plt.ylabel("Accident Count")
    plt.grid(True)
    plt.show()
    print("Hourly Accident Trend Completed\n")
else:
    print("'Start_Time' column not found!\n")

print("EDA Completed Successfully!")

import folium
from folium.plugins import HeatMap
import pandas as pd

# Load dataset
df = pd.read_csv("accidents_cleaned.csv")

print("Creating accident heatmap, please wait...\n")

# Keep only rows with valid location data
df_map = df[['Start_Lat', 'Start_Lng']].dropna()

# Use only first 25k points for performance
df_map = df_map.head(25000)

# Create base map
acc_map = folium.Map(location=[df_map['Start_Lat'].mean(), df_map['Start_Lng'].mean()],
                     zoom_start=5,
                     tiles='cartodbpositron')

# Add heatmap
HeatMap(data=df_map[['Start_Lat', 'Start_Lng']].values.tolist(),
        radius=8,
        blur=6).add_to(acc_map)

# Save map
acc_map.save("Accident_Heatmap.html")

print("Heatmap generated successfully!")
print("Saved as: Accident_Heatmap.html")
acc_map
