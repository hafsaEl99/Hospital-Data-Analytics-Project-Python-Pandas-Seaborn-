import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the patient dataset
data = pd.read_csv('patients.csv')

print("Hospital Patient Data Overview:\n")
print(data.head())

# Calculate key metrics
total_patients = len(data)
heart_cases = len(data[data['HeartDisease'] == 'Yes'])
healthy_cases = len(data[data['HeartDisease'] == 'No'])
avg_bp = data['BloodPressure'].mean()
avg_chol = data['Cholesterol'].mean()

print("\nSummary Statistics:")
print(f"Total Patients: {total_patients}")
print(f"Heart Disease Cases: {heart_cases}")
print(f"Healthy Patients: {healthy_cases}")
print(f"Average Blood Pressure: {avg_bp:.1f}")
print(f"Average Cholesterol: {avg_chol:.1f}\n")

# Visualization 1: Heart Disease Distribution
plt.figure(figsize=(6,4))
sns.countplot(x='HeartDisease', data=data, palette='coolwarm')
plt.title('Heart Disease Distribution')
plt.xlabel('Heart Disease')
plt.ylabel('Number of Patients')
plt.show()

# Visualization 2: Average Blood Pressure by Gender
plt.figure(figsize=(6,4))
sns.barplot(x='Gender', y='BloodPressure', data=data, palette='Blues', ci=None)
plt.title('Average Blood Pressure by Gender')
plt.xlabel('Gender')
plt.ylabel('Blood Pressure')
plt.show()

# Visualization 3: Cholesterol vs. Age
plt.figure(figsize=(8,5))
sns.scatterplot(x='Age', y='Cholesterol', hue='HeartDisease', data=data, palette='coolwarm')
plt.title('Cholesterol vs Age (Colored by Heart Disease Status)')
plt.xlabel('Age')
plt.ylabel('Cholesterol')
plt.show()

# Visualization 4: Correlation Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(data[['Age','BloodPressure','Cholesterol']].corr(), annot=True, cmap='YlOrRd')
plt.title('Correlation Between Key Health Indicators')
plt.show()
