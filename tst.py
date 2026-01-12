import pyodbc

# Replace with your database connection details
server = r'HSU\SQLEX'
database = 'movingstock'
username = 'hsu zarni Maung'
driver_name='SQL SERVER'
password = ''
connection_string=f"""DRIVER={{{driver_name}}};
SERVER={server};DATABASE={database};Trust_Connection=yes;"""
conn=pyodbc.connect(connection_string)
print(conn)
cursor = conn.cursor()
cursor.execute("INSERT INTO dbo.stock  VALUES (?, ?, ?,?,?,?,?,?,?)",
               (1, 'xx', '2/12/2024',3.1,4.1,22,1,2,3))
conn.commit()
cursor.close()
conn.close()