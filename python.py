import pandas as pd 
df_raw = pd.read_csv('students_data_raw.csv')
df=df_raw.copy()
print("RAW DATASET - Spot the Problems!")
print("*==*" * 100)
print("first 5 dataset")
print(df.head(5))
print("Dataset information")
print("*==*" * 100)
print(df.info())
print("Statical summery of dataset")
print("*==*" * 100)
print(df.describe())
print(df.shape)
missing_value= df.isnull().sum()
print(missing_value)
# missing_value= df.isnull().sum().idxmax()
# print(missing_value)
# print(f"\nTotal missing values: {missing_value.sum()}")

# Standerdize the text
print("Names BEFORE cleaning:")
print(df['name'].head(10).to_list())
print(df['name'].str.strip().str.title())
print(df['age'].max())



# duplication of colomns
duplicate_columns= df.columns.difference(['student_id'])
num_duplicate=df.duplicated(subset=duplicate_columns).sum()
print(f"Number of duplicate rows: {num_duplicate}")
if num_duplicate > 0:
    print("\nDuplicate rows:")
    print(df[df.duplicated(subset=duplicate_columns, keep=False)])
duplicate_columns = df.columns.difference(['student_id'])
rows_before = len(df)
df.drop_duplicates(subset=duplicate_columns, keep='first', inplace=True)
rows_removed = rows_before - len(df)

print(f"Rows before: {rows_before}")
print(f"Rows after removing duplicates: {len(df)}")
print(f"Duplicates removed: {rows_removed}") 

# how to handle missing value
print("before the handle missing value")
print(df.isnull().sum())
print('first clear the dataset colomn name')
df.dropna(subset=['name'], inplace=True)
print(df.isnull().sum())
# measure the mean of attendance
attendance_mean=df['attendance_percentage'].mean()
df['attendance_percentage']=df['attendance_percentage'].fillna(attendance_mean)
print("\n After handling missing value ")
print(df.isnull().sum())




print('\n Data after missingvalue remove ')
print(df.dtypes)
# grade converted into number and fill missing value
print(df[['name','grade']].head(15))
df['grade']= pd.to_numeric(df['grade'],errors='coerce')
grade_medion= df['grade'].median()
df['grade']= df['grade'].fillna(grade_medion)
print(df[['name','grade']].head(15))

# remove outlier by different technique


print('\n impossible age:: ')
impossible_age=df[(df['age']<0) |(df['age']>100) ]
print(impossible_age)
valide_age=df[(df['age']>18) & (df['age']<=100)]['age']
age_medion= valide_age.median()
print(age_medion)
df.loc[(df['age']<0)|(df['age']>=100), 'age']=age_medion
print(f"\nImpossible ages replaced with median: {age_medion}")

# standarize gender colomn
print(df['gender'].unique())
df['gender']=df['gender'].str.strip().str.lower()
gender_mapping = {
    'male': 'Male',
    'm': 'Male',
    'female': 'Female',
    'f': 'Female'
}
df['gender'] = df['gender'].replace(gender_mapping)
print("\nUnique gender values AFTER cleaning:")
print(df['gender'].unique())
# standerize city 
print("Cities BEFORE cleaning:")
print(sorted(df['city'].unique()))
df['city'] = df['city'].str.strip().str.title()

print("\nCities AFTER cleaning:")
print(sorted(df['city'].unique()))
print("\nCity names standardized!")

print("BEFORE (Raw Data):")
print("=" * 100)
print(df_raw.head(10))

print("\n\nAFTER (Cleaned Data):")
print("=" * 100)
print(df.head(10))


