import pandas as pd

# Load the cleaned Excel file
df = pd.read_excel('cleaned_competencies.xlsx')

# Print the DataFrame to see all columns
print("Columns:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())

# Get list of competencies
competencies = df[['Competency Code', 'Competency Statement']].to_dict('records')

# Print the number and list
print(f"\nNumber of competencies: {len(competencies)}")
for i, comp in enumerate(competencies, 1):
    print(f"{i}. {comp['Competency Code']}: {comp['Competency Statement']}")
