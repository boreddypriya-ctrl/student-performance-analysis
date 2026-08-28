import pandas as pd

df = pd.read_csv("../data/student_performance.csv")

# Handle missing values
numeric_columns = df.select_dtypes(include="number").columns
df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].median())

# Remove duplicate rows
df = df.drop_duplicates()

# Encode categorical columns
categorical_columns = df.select_dtypes(include="object").columns
if len(categorical_columns) > 0:
    df = pd.get_dummies(df, columns=categorical_columns, drop_first=True)

# Save processed data
df.to_csv("../data/student_performance_processed.csv", index=False)