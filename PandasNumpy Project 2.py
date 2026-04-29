import pandas as pd
import numpy as np

df = pd.read_csv("employees.csv")

print(df.head())

########################################
import pandas as pd
import numpy as np

df = pd.read_csv("employees.csv")

filtered = df.isnull().sum() #checking for missing values

print(filtered)

##########################################
import pandas as pd
import numpy as np

df = pd.read_csv("employees.csv")

df_dropped = df.dropna()

df["Gender"] = df["Gender"].fillna("Unknown")
df["Team"] = df["Team"].fillna("Unassigned")

print(df)

###########################################
import pandas as pd
import numpy as np

pd.set_option("display.max_rows", None)   # show ALL rows, no truncation
pd.set_option("display.max_columns", None) # show ALL columns, no wrapping


df = pd.read_csv("employees.csv")

df_check_salary = df.sort_values("Salary")
df_salary_indesc = df.sort_values("Salary",ascending=False)
df_team_salary = df.sort_values(["Team","Salary"])

print(df.head(100))

##########################################
import pandas as pd
import numpy as np

df = pd.read_csv("employees.csv")

df_salary_average = df.groupby("Team")["Salary"].mean()
df_employee_count = df.groupby("Team")["Salary"].count()
df_salary_gender = df.groupby("Gender")["Salary"].mean()

print(df_salary_gender)

#########################################
import pandas as pd
import numpy as np

df = pd.read_csv("employees.csv")

#df_salary = df.groupby("Team")["Salary"].mean().sort_values(ascending=False)
df_salary_allcount = df.groupby("Team")["Salary"].agg(["mean", "min", "max", "count"])

print(df_salary_allcount)

#########################################
import pandas as pd

df = pd.read_csv("employees.csv")

#location_df = df.loc[0, "Salary"]              # by label
#location_df = df.iloc[12, 5]                    # by position
location_df1 = df.loc[df["Salary"] > 100000, ["First Name", "Team"]]
#print(location_df1)

print(df.iloc[12, 5]) # can directly use this to get the result

##############################################
import pandas as pd

employees_df = pd.read_csv("employees.csv")
employeestest_df = pd.read_csv("employeesmergetest.csv")  #need to files with matching columns to work

# Two related datasets get combined by a shared column (like "Team" or "ID")
merged = pd.merge(employees_df, employeestest_df, on="Salary", how="left")
print (merged)

###########################################
import pandas as pd

df = pd.read_csv("employees.csv")

pivot_df = df.pivot_table(values="Salary", index="Team", columns="Gender", aggfunc="mean")
print(pivot_df)
########################################
import pandas as pd

df = pd.read_csv("employees.csv")

df["Start Date"] = pd.to_datetime(df["Start Date"])
df["Start Year"] = df["Start Date"].dt.year
df[df["Start Date"] > "2015-01-01"]
print(df)
##################################################
import pandas as pd

df = pd.read_csv("employees.csv")

df["First Name"].str.upper()
df["First Name"].str.contains("an", case=False)
df["Team"].str.replace("Business Development", "BizDev")

print(df)

###################################################


