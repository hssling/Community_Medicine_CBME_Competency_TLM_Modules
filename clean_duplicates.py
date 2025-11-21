import pandas as pd

# Load the Excel file
df = pd.read_excel('CBME_Master_Competency_List_Filterable_cm_PERFECT.xlsx')

print('Original shape:', df.shape)

# Remove duplicates based on 'Competency Code'
df_clean = df.drop_duplicates(subset=['Competency Code'])

print('After drop duplicates:', df_clean.shape)

# Save the cleaned DataFrame to a new Excel file
df_clean.to_excel('cleaned_competencies.xlsx', index=False)

print('Number of unique competencies:', len(df_clean))
