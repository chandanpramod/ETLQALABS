
# import pandas as pd
from pandas import DataFrame
from pandas.io.sas.sas_constants import encoding_names

# df_csv=pd.read_csv(r'C:\Users\Admin\PycharmProjects\ETLQALABS\pythonProject\Pandas_Learning\emp.csv')
# print(df_csv)


# Pandas is external open source library
# used for data manuplation and analysys used by data anlyst

# Padas provide 2 type of data structure
# 1. DataFrame-table like structure having rows and columns(more than 1 col)
# Eno     ename
# 1         A
# 2         B
# 3         C

# 2.Serise- if there singe column that called serise
# Eno
# 1
# 2
# 3

# import pandas as pd
# df_emp=pd.read_csv('emp.csv')
# print(df_emp)
# print(type(df_emp))
# print(df_emp['Eno'])

# srs_emp1=df_emp['emp no']
# srs_emp2=df_emp['ename']
# print(srs_emp1)
# print(type(srs_emp1))
#  print(srs_emp2)
#  print(type(srs_emp2))

# If want to prit 2 col

# df_2col=df_emp[['ename','salary']]
# # print(df_2col)
# df_3col=df_emp[['ename','salary','dept']]
# # print(df_3col)
# df_4col=df_emp[['ename','salary','dept','age']]
# print(df_4col)
# ====================================================================================================

# Functions availabe in the Padas
# import pandas as pd
# df_emp1=pd.read_csv('emp1.csv',delimiter=" ")

# print(df_emp1)
#
# df_emp=pd.read_csv('emp.csv',delimiter=',')
# print(df_emp)
#
# sr_eno=df_emp1['empno']
# print(sr_eno)

# Read selected column from the list(empno,ename,salary)
# import pandas as pd
# df_emp=pd.read_csv('emp.csv',delimiter=",",usecols=['emp no','ename','salary'])
# print(df_emp)

# Read selected column and rows from the list and set empno as inex(empno,ename,salary)
# import pandas as pd
# df_emp=pd.read_csv('emp.csv',delimiter=",",usecols=['emp no','ename','salary'],index_col='emp no')
# print(df_emp)

# Read selected column and specific index(eg 3)
# import pandas as pd
# df_empno=pd.read_csv('emp.csv',delimiter=",",usecols=['emp no','salary'])
# print(df_empno)
# print(df_empno.loc[0])
# print(df_empno.loc[2])
#
# print(df_empno.iloc[0])
# print(df_empno.iloc[2])


# Datatype of each columns
# import pandas as pd
# df_emp=pd.read_csv('employees.csv')
# print(df_emp.dtypes)

# print(df_emp.head())
# print(df_emp.head(10))

# print(df_emp.tail())
# print(df_emp.tail(10))
# print(df_emp.info())


# Change data type
# Convert dtye of salary from int to float
import pandas as pd
# df_emp=pd.read_csv('employees.csv',dtype={'Salary':float,'Bonus %':object})
# print(df_emp[['Salary','Bonus %']])
# print(df_emp.dtypes)
# print(df_emp['Salary']+int(100))




# df_5=df_emp[['Salary','Bonus %','Start Date']].head()
# print(df_5)
# print(df_5.dtypes)    #Object
# df_emp=pd.read_csv('employees.csv',delimiter=',', parse_dates=['Start Date'])
# print(df_emp.dtypes)  # Start Date           datetime64[ns]
#
# print(df_emp['Start Date'].head().dt.year)    # if my Date datatype is datetime
# print(df_emp['Start Date'].head().dt.month)   # if my Date datatype is datetime
# print(df_emp['Start Date'].head().dt.day)     # if my Date datatype is datetime


# If files does not have headers
# import pandas as pd
# df_no_header=pd.read_csv('employees_no_header.csv')
# print(df_no_header.head())

# Assigne header names to each columns/header

# df_no_header=pd.read_csv('employees_no_header.csv',names=['First' 'Name','Gender','Start Date',
#                                                           'Salary','Bonus %','Senior Management','Team'])
# df_5=df_no_header.head(5)
# # print(df_5)
# #copy one fle to another file:- Create new file
# df_5.to_csv('Copy_5emp')      #Create file having 1st columns as indexes ceated by pandas
# df_5.to_csv('Coy_employees',index=False)
# df_copy=pd.read_csv('Coy_employees')
# print(df_copy)


# Performance Part-  if file ia very very huge
# import pandas as pd
# df=pd.read_csv('customers_data.csv')        #300MB
# print(df.tail())
# if the file is very very huge- then pandas unable to read file then pyspark come in to picture


# reading big file in peice/chynks for better performance
# import pandas as pd
# set=1
# for rws in pd.read_csv('customers_data.csv',chunksize=10000,index_col='Index'):
#     print("Set",set,"-->",rws)
#     set=set+1


# Another way
# import pandas as pd
# df_large_file=pd.read_csv('customers_data.csv')   #here low_memory =True by default
# print(df_large_file.count())

# import pandas as pd
# df_large_file=pd.read_csv('customers_data.csv',low_memory=False) # To availd any data correuption
# print(df_large_file)
#

# Read zip file
# import pandas as pd
# df_gz=pd.read_csv('customers_data.csv.gz') # To availd any data correuption
# print(df_gz)

# If we want to read few lines= 10 to 20
# import pandas as pd
# df_lines=pd.read_csv('customers_data.csv')
# # print(df_lines)
# print(df_lines.head(20).tail(10))


# if wanted to read directly from file
# import pandas as pd
# df_lines=pd.read_csv('customers_data.csv',skiprows=10,nrows=10) # it will skip firt 10 rows and start next 10 rows only
# print(df_lines)











































