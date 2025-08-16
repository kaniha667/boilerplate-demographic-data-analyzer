import pandas as pd

# Load the dataset
df = pd.read_csv("adult.data.csv")
race_count = df['race'].value_counts()
print("Race Count:\n", race_count)
average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)
print("Average age of men:", average_age_men)
percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)
print("Percentage with Bachelors degrees:", percentage_bachelors)
higher_edu = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
higher_edu_rich = df[higher_edu]['salary'] == '>50K'
higher_education_rich = round(higher_edu_rich.mean() * 100, 1)
print("Higher education rich %:", higher_education_rich)
lower_edu = ~higher_edu
lower_edu_rich = df[lower_edu]['salary'] == '>50K'
lower_education_rich = round(lower_edu_rich.mean() * 100, 1)
print("Lower education rich %:", lower_education_rich)

# Minimum working hours
min_work_hours = df['hours-per-week'].min()
print("Minimum work hours per week:", min_work_hours)

# Rich percentage among minimum hour workers
min_workers = df[df['hours-per-week'] == min_work_hours]
rich_min_workers = (min_workers['salary'] == '>50K').mean()
rich_percentage = round(rich_min_workers * 100, 1)
print(f"Percentage of rich among those who work {min_work_hours} hours/week:", rich_percentage)

# Country with highest % of rich people
country_salary = df.groupby('native-country')['salary'].value_counts(normalize=True).unstack()
country_salary = country_salary.fillna(0)
country_salary['>50K'] = country_salary['>50K'] * 100

country_most_rich = country_salary['>50K'].idxmax()
highest_earning_country_percentage = round(country_salary['>50K'].max(), 1)

print("Country with highest % of rich people:", country_most_rich)
print("Highest earning country percentage:", highest_earning_country_percentage)

#Top Occupation in India Among Rich
top_IN_occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]['occupation'].value_counts().idxmax()
print("Top occupation in India among rich:", top_IN_occupation)

