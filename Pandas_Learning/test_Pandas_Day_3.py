#Concat:- Concat used to combine the datafrmes either along the rows(X-Axis) or along the columns(Y-Axis)

# import pandas as pd
# df_emp=pd.read_csv('employees_details_empid.csv')
# df_sal=pd.read_csv('salary.csv')
# # Vertical Conactination
# df_ver_axis_0=pd.concat([df_emp,df_sal],axis=0)
# # Stag the data one after another veritcally-
# # print(df_ver_axis_0)
# df_hor_axis_1=pd.concat([df_emp,df_sal],axis=1)
# print(df_hor_axis_1)

# Reading other files:-
# Parquet- it is encoded and can not read it duectly
# import pandas as pd
# df_emp=pd.read_csv('employees_3.csv')
# print(df_emp)
# convrt and save this emplyees data in parquet file format
# df_emp.to_parquet("employees_parqut.parquet",engine='pyarrow')
# df_parqt=pd.read_parquet('employees_parqut.parquet')
# print(df_parqt)


#excel:-file
# import pandas as pd
# df_excel_sheet1=pd.read_excel('employees_excel.xlsx',sheet_name='employees_1')   #Reading sheet 1 data
# print(df_excel_sheet1)
# to read 2nd sheet data
# df_exel_sheet2=pd.read_excel('employees_excel.xlsx', sheet_name='employees_2')   #Reading sheet 2 data
# print(df_exel_sheet2)


# Reading sql table
# Database connectiviy
# Syantax:- pd.read_sql('Query','connection_info')
# import pandas as pd
# import cx_Oracle
# import pyodbc
# import oracledb
# from sqlalchemy import create_engine


#DB connection for my oracle db

#Way-1 using  cx_Oracle
# orale_engine_con=create_engine("oracle+cx_oracle://system:admin@localhost:1521/x")

#Way-2 using  oracledb
# oracle_conn=oracledb.connect(user="system",password='Pramod@123',dsn='localhost:1521/x')



# Connection to SSMS
# ssms_db_con=pyodbc.connect('DRIVER={SQL SERVER};' + 'Server=PRAMOD\\SQLEXPRESS;' +
#                       'Database=SQL_44;' + 'Trusted_connection=True')


# Connection to mysql
# mysql_engine=create_engine("mysql+pymysql://root:Pramod%40123@localhost:3306/test_db")
#
# print("Database connected Successfully........!!!")

#Reading data from SSMS

# ssms_query="select * from [dbo].[countries]"

# mysql_query='select * from users'

# df_ssms=pd.read_sql(ssms_query,ssms_db_con)

# df_mysql=pd.read_sql(mysql_query,mysql_engine)
#
# print(df_ssms)
#
# print(df_mysql)
#
# print(type(df_mysql))
#
# print(type(df_ssms))













# # Read the data from SSMS and Write this data into mysql db
# import pandas as pd
# import cx_Oracle
# import pyodbc
# from sqlalchemy import create_engine
#
# # Connection to SSMS
# ssms_db_con=pyodbc.connect('DRIVER={SQL SERVER};' + 'Server=PRAMOD\\SQLEXPRESS;' +
#                       'Database=SQL_44;' + 'Trusted_connection=True')
# # Connection to mysql
# mysql_engine=create_engine("mysql+pymysql://root:Pramod%40123@localhost:3306/test_db")
#
# # # read data from ssms
# ssms_query="select * from [dbo].[departments];"
# df_read_ssms=pd.read_sql(ssms_query,ssms_db_con)
# # # write the data into the mysql
# df_mysql_written=df_read_ssms.to_sql("departments_data",mysql_engine,index=False)
















# # Read the data from mysql and Write this data into ssms db
# import pandas as pd
# import pyodbc
# import sqlalchemy as sql
#
# # Connection to SSMS
# ssms_db_con=pyodbc.connect('DRIVER={SQL SERVER};' + 'Server=PRAMOD\\SQLEXPRESS;' +
#                       'Database=SQL_44;' + 'Trusted_connection=True')
# # Connection to mysql
# mysql_engine=sql.create_engine("mysql+pymysql://root:Pramod%40123@localhost:3306/test_db")
#
#
# # read data from mysql
# my_query="select * from users"
# df_read_mysql=pd.read_sql(my_query,mysql_engine)
# print(df_read_mysql)
# # # write the data into the mysql
# df_written_to_ssms=df_read_mysql.to_sql("users_data",ssms_db_con)  #Showing error



#Scenarion 1:
# We have souce data in mysql db and target in ssms db
# We need to compare if both source and target are matces

# import pandas as pd
# import pyodbc
# from pyodbc import connect
# from sqlalchemy import create_engine
#
# # Source- mysql
# # Connection to mysql
# mysql_engine=create_engine("mysql+pymysql://root:Pramod%40123@localhost:3306/test_db")
# source_query="select * from departments_data where department_name !='Shipping'"
# df_source=pd.read_sql(source_query,mysql_engine)
# # print(df_source)
#
# # Target sql servr
# # Connection to sql servr
# ssms_db_con=pyodbc.connect('DRIVER={SQL SERVER};' + 'Server=PRAMOD\\SQLEXPRESS;' +
#                       'Database=SQL_44;' + 'Trusted_connection=True')
# target_query="select * from [dbo].[departments] where department_name !='Shipping'"
# df_target=pd.read_sql(target_query,ssms_db_con)
# # print(df_target)
# result=df_source.equals(df_target)
#
# if result==True:
#     print("Data matches between source and target")
# else:
#     print('Data not matches between source and target')


# assert df_source.equals(df_target),'Data not matches between source and target'



# in the form of test case
# import pandas as pd
# import pyodbc
# from sqlalchemy import create_engine
# # Source- mysql
# # Connection to mysql-Source
# mysql_engine = create_engine("mysql+pymysql://root:Pramod%40123@localhost:3306/test_db")
# source_query = "select * from departments_data;"
#
# # Connection to sql servr-Target
# ssms_db_con = pyodbc.connect('DRIVER={SQL SERVER};' + 'Server=PRAMOD\\SQLEXPRESS;' +
#                                  'Database=SQL_44;' + 'Trusted_connection=True')
#
# target_query = "select * from [dbo].[departments]"
# target_query1 = "select * from [dbo].[departments] where department_name='Shipping';"
#
# def test_datacomparision():
#     df_source = pd.read_sql(source_query, mysql_engine)
#     df_target = pd.read_sql(target_query, ssms_db_con)
#     assert df_source.equals(df_target), 'Data not matches between source and target'
#
#     # if result == True:
#     #     print("Data matches between source and target")
#     # else:
#     #     print('Data not matches between source and target')
# # test_datacomparision()
#
# def test_datacomparision1():
#     df_source = pd.read_sql(source_query, mysql_engine)
#     df_target1 = pd.read_sql(target_query1, ssms_db_con)
#     assert df_source.equals(df_target1), 'Data not matches between source and target'








#Scenarion 2:
# We have souce data in mysql db and target in ssms db
# We need to compare if one of the record from source is loaded successfully in target or not


# import pandas as pd
# import pyodbc
# from sqlalchemy import create_engine
# # Source- mysql
# # Connection to mysql-Source
# mysql_engine = create_engine("mysql+pymysql://root:Pramod%40123@localhost:3306/test_db")
# source_query = "select * from departments_data where department_name ='Sales';"
#
# # Connection to sql servr-Target
# ssms_db_con = pyodbc.connect('DRIVER={SQL SERVER};' + 'Server=PRAMOD\\SQLEXPRESS;' + 'Database=SQL_44;' + 'Trusted_connection=True')
# target_query = "select * from [dbo].[departments]"
#
# def test_one_row_check_in_target():
#     df_src=pd.read_sql(source_query,mysql_engine)
#     df_target=pd.read_sql(target_query,ssms_db_con)
#     print("Data from Source", df_src)
#     print("Data from Target",df_target)
#     result=df_src['department_name'].isin(df_target['department_name']).sum()
#     print(result)
#     assert result>0,'Record not available in target'
#     # or another way
#     result=df_src.equals(df_target)
#     print(result)
#     assert result==True,'Record not available in target'
