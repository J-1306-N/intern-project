import pandas as pd

# 1. We Read CSV File
columns_needed = ['INTERN_ID', 'NAME', 'DOMAIN', 'Tasks_Assigned', 'Tasks_Completed', 'Project_Status', 'Remarks']
df = pd.read_csv("intern_data.csv", usecols=lambda x: x.strip() in columns_needed)
df = df.reindex(columns=columns_needed)

# 2. Task Completion Percentage & Categories 
df['Completion_Percentage'] = (df['Tasks_Completed'] / df['Tasks_Assigned']) * 100
df['Completion_Percentage'] = df['Completion_Percentage'].round(2)

def get_performance_category(percentage):
    if percentage >= 90: return 'Excellent'
    elif percentage >= 75: return 'Good'
    elif percentage >= 50: return 'Average'
    else: return 'Needs Improvement'

df['Performance_Category'] = df['Completion_Percentage'].apply(get_performance_category)

# ==================== DAY 4 LOGIC START ====================

# 3. Overall performance counts group wise summary
summary_counts = df['Performance_Category'].value_counts()

# 4. Domain-Wise Average Performance
domain_summary = df.groupby('DOMAIN')['Completion_Percentage'].mean().round(2)

# 5. NEW LOGIC: Project Status Update (100% = Completed, Else = In Progress)
df['Project_Status'] = df['Completion_Percentage'].apply(lambda x: 'Completed' if x == 100 else 'In Progress')

# 6. Top Performing Intern
top_percentage = df['Completion_Percentage'].max()
top_interns = df[df['Completion_Percentage'] == top_percentage]

# 7. We Are Exporting The Analyzed Data To A New CSV File 
df.to_csv("final_intern_report.csv", index=False)
print("\n Success: 'final_intern_report.csv' has been created/updated!")

# 8. We Save All Details As File Summary 
with open("project_summary_report.txt", "w", encoding="utf-8") as f:
    f.write("--- Overall Performance Summary Count ---\n")
    f.write(summary_counts.to_string() + "\n\n")
    
    f.write("--- Domain-Wise Average Performance ---\n")
    f.write(domain_summary.to_string() + "\n\n")
    
    f.write("--- Top Performing Intern ---\n")
    f.write(top_interns[['INTERN_ID', 'NAME', 'DOMAIN', 'Completion_Percentage']].to_string(index=False))

print(" Success: 'project_summary_report.txt' has been updated in your folder!")

# 9. Display Output As A Full Table In The Terminal
print("\n--- Final Full Report View (With Dynamic Status) ---")
print(df[['INTERN_ID', 'NAME', 'DOMAIN', 'Completion_Percentage', 'Performance_Category', 'Project_Status']].to_string(index=False))