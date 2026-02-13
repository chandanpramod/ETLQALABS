# Filter/Sorting/Merge(Join)/Groupby- using pandas

# Filter (whee claue in SQL)
# import pandas as pd
# df_emp=pd.read_csv('employees.csv')
# print(df_emp.head())
# Q. find all male employees?
# sql: select * from emp where 'Gender'='male';
# df_male=df_emp['Gender']=='Male'
# print(df_male)
# print(df_emp[df_male])
# print(df_emp[df_male].head())

# Q : if user want to non Male employees
# df_male=df_emp['Gender']!='Male'
# print(df_emp[df_male])

# Q find the employee belongs from team finance or legal
# SQL: select * from emp where Team in ('Fanance', 'Legal')
# df_Fin=df_emp['Team']=='Finance'
# df_Leg=df_emp['Team']=='Legal'
# df_F_L=df_Fin | df_Leg    # Symbol '|' act as or operator
# print(df_emp[df_F_L])

# Q:Find the employees are from Team 'Business Development' and salary >142000
# sql: select * from emp where 'Gender'='male' and salary>=142000;
# df_team_bus=df_emp['Team']=='Business Development'
# df_sal=df_emp['Salary']>=142000
# df_bus_sal=df_team_bus & df_sal
# print(df_emp[df_bus_sal])


# Q:Find the employees are from Team 'Business Development' and salary not equels 142000
# sql: select * from emp where 'Gender'='male' and salary!=142000;
# df_team_bus=df_emp['Team']=='Business Development'
# df_sal=df_emp['Salary']!=142000
# df_bus_sal=df_team_bus & df_sal
# print(df_emp[df_bus_sal])


#======================================================================================================================

#Sorting data in asending or dcending order

# There are 2 ways how we can sorting the data
#1. Sort by values- with any column
#2. Sort by function-less likely use
# Q: sort the eployees data in asendig order of salary (lowerst to hghest)
# SQL: selectn* from emp order by salary asc;
# import pandas as pd
# df_emp=pd.read_csv('employees.csv')
# # print(df_emp)
# df_sal_asc=df_emp.sort_values(by='Salary',ascending=True)
# print(df_sal_asc['Salary'])


# # Q: sort the eployees data in descending order of salary (highest to lowest)
# # SQL: selectn* from emp order by salary desc;
# import pandas as pd
# df_emp=pd.read_csv('employees.csv')
# # print(df_emp)
# df_sal_asc=df_emp.sort_values(by='Salary',ascending=False)
# print(df_sal_asc['Salary'])



#  Q: sort the eployees data in descending order of salary and ascending order of Team
# # SQL: select * from emp order by salary desc, Team asc;
# import pandas as pd
# df_emp=pd.read_csv('employees.csv')
# # print(df_emp)
# df_sort=df_emp.sort_values(by=['Team','Salary'],ascending=[True,False])
# print(df_sort[['First Name','Salary','Team']])


# Sort by index column:-
# import pandas as pd
# df_data=pd.read_csv('Data-company.csv',index_col='Symbol')
# print('Original Dataframe before Sorting',df_data)
# df_sort_asc=df_data.sort_index(ascending=True)    #Ascending
# print(df_sort)
# df_sort_desc=df_data.sort_index(ascending=False)    #Decending
# print(df_sort_desc)

# df_data=df_sort_asc
# print(' Original Dataframe After Sorting',df_data)

# or
# import pandas as pd
# df_data=pd.read_csv('Data-company.csv',index_col='Symbol')
# print('Original Dataframe before Sorting',df_data)
# df_data.sort_index(ascending=True,inplace=True)    #Ascending
# print('Original Dataframe after Sorting',df_data)



# import pandas as pd
# df_data=pd.read_csv('Data-company.csv',index_col='Symbol')
# print('Original Dataframe before Sorting',df_data)
# df_data=df_data.sort_index(ascending=True)    #Ascending
# print('Original Dataframe after Sorting',df_data)





#====================================================================================================================
# Group by-Grouping the data

# Q:Get the count of employees in each Team
# SQL: select Team, count(*) from emp group by Team;
# import pandas as pd
# df_emp=pd.read_csv('employees.csv')
# print(df_emp)
# df_result=df_emp.groupby('Team')[['Gender']].count()
# print(df_result)
# print(type(df_result))          #Dataframe
#
# df_result=df_emp.groupby('Team')[['Salary']].sum()
# print(df_result)
# print(type(df_result))      #Dataframe
# df_result.rename(columns = {'Team':'Count of employees'}, inplace=True)
# print(df_result)


# Aggregation functions: sum(),count(),mean(),max(),min(),avg()

# Q:Get the count of employees salary , total salary, max salary, min salary per team/department
# SQL: select team,count(*),max(salary),sum(salary),min(salary) from employees group by team;
# import pandas as pd
# df_emp=pd.read_csv('employees.csv')
# df_result=(df_emp.groupby('Team')[['Salary']].agg(['sum','max','min','count','mean'])).reset_index()
#
# df_result.rename(columns={'sum':'Total_salary','max':'Maximun Salary','min':'Minimum Salary',
#                                    'count':'employee count','mean':'Mean of salary'},inplace=True)
# print(df_result)


# Groupby multiple columns

# Q:
#
# import pandas as pd
# df=pd.read_csv('employees_3.csv')
# df_result=df.groupby(['Team','Year'])['Emp No'].count().reset_index().rename(columns = {'Emp No':'Count of employee joined'})
# print(df_result.head(60))


#Applying filter on the result of group by clause
# import pandas as pd
# df=pd.read_csv('employees_3.csv')
# df_result=df.groupby(['Team','Year'])['Emp No'].count()
# # print(df_result)
# filter=df_result.apply(lambda x:x>1)
# # print(filter)
# df_final=df_result[filter]
# print(df_final)


# Q: get the all dept where we have total salary>5000000
# import pandas as pd
# df=pd.read_csv('employees_3.csv')
# grp_data=df.groupby(['Team'])[['Salary']].sum()
# # print(df_result)
# filter=grp_data.apply(lambda Salary :Salary>5000000)
# final_data=grp_data[filter].reset_index()
# print(final_data)


# Another way

# import pandas as pd
# df=pd.read_csv('employees_3.csv')
# grp_data=df.groupby(['Team'])[['Salary']].sum()
# # print(grp_data)
# filter=grp_data['Salary']>5000000
# final_result=grp_data[filter].reset_index()
# print(final_result)


#Join/Merge
# Merge Syntax
# Inner join
# SQL: select e.eno,e.ename,s.salary from employees as e inner join salary s on e.emono=s.empno;

# import pandas as pd
# df_emp=pd.read_csv('employees_details.csv')
# df_sal=pd.read_csv('salary.csv')
# df_join=df_emp.merge(df_sal, on='Emp No',how='inner')
# print(df_join)

# # left join
# # SQL: select e.eno,e.ename,s.salary from employees as e left join salary s on e.emono=s.empno;
#
# import pandas as pd
# df_emp=pd.read_csv('employees_details.csv')
# df_sal=pd.read_csv('salary.csv')
# df_join=df_emp.merge(df_sal, on='Emp No',how='left')
# print(df_join)


# right join
# SQL: select e.eno,e.ename,s.salary from employees as e right join salary s on e.emono=s.empno;

# import pandas as pd
# df_emp=pd.read_csv('employees_details.csv')
# df_sal=pd.read_csv('salary.csv')
# df_join=df_emp.merge(df_sal, on='Emp No',how='right')
# print(df_join)

# full outer join
# SQL: select e.eno,e.ename,s.salary from employees as e full outer join salary s on e.emono=s.empno;

# import pandas as pd
# df_emp=pd.read_csv('employees_details.csv')
# df_sal=pd.read_csv('salary.csv')
# df_join=df_emp.merge(df_sal, on='Emp No',how='outer')
# print(df_join)

# if common column/keys/values column having different names

#inner
# import pandas as pd
# df_emp=pd.read_csv('employees_details_empid.csv')
# df_sal=pd.read_csv('salary.csv')
# # print(df_emp)
# # print(df_sal)
# df_join=df_emp.merge(df_sal,left_on='Emp ID',right_on='Emp No', how='inner')
# print(df_join)


# # left
# import pandas as pd
# df_emp=pd.read_csv('employees_details_empid.csv')
# df_sal=pd.read_csv('salary.csv')
# # print(df_emp)
# # print(df_sal)
# df_join=df_emp.merge(df_sal,left_on='Emp ID',right_on='Emp No', how='left')
# print(df_join)


# right
# import pandas as pd
# df_emp=pd.read_csv('employees_details_empid.csv')
# df_sal=pd.read_csv('salary.csv')
# # print(df_emp)
# # print(df_sal)
# df_join=df_emp.merge(df_sal,left_on='Emp ID',right_on='Emp No', how='right')
# print(df_join)

# full outer
# import pandas as pd
# df_emp=pd.read_csv('employees_details_empid.csv')
# df_sal=pd.read_csv('salary.csv')
# # print(df_emp)
# # print(df_sal)
# df_join=df_emp.merge(df_sal,left_on='Emp ID',right_on='Emp No', how='outer')
# print(df_join)






import pandas as pd
import pyodbc
from sqlalchemy import create_engine
# Source- mysql
# Connection to mysql-Source
mysql_engine = create_engine("mysql+pymysql://root:Pramod%40123@localhost:3306/test_db")
source_query = "select * from departments_data where department_name ='Shipping';"
df_src=pd.read_sql(source_query,mysql_engine)
print(type(df_src))
# Connection to sql servr-Target
ssms_db_con = pyodbc.connect('DRIVER={SQL SERVER};' + 'Server=PRAMOD\\SQLEXPRESS;' + 'Database=SQL_44;' + 'Trusted_connection=True')
target_query = "select * from [dbo].[departments]"
df_target=pd.read_sql(target_query,ssms_db_con)
print(type(df_target))
print(df_src['department_id'].isin(df_target['department_id']))

assert df_src['department_id'].isin(df_target['department_id']),'Record not in target'


# assert df_src['department_name'].isin(df_target['department_name'])














































