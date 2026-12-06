import pyodbc

server = r"ANISH\SQLEXPRESS"
driver = "ODBC Driver 18 for SQL Server"

connection_string = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    "DATABASE=master;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

connection = pyodbc.connect(connection_string)
connection.autocommit = True

cursor = connection.cursor()

database_name = "BooksETL_DB"

cursor.execute(f"""
IF DB_ID('{database_name}') IS NULL
BEGIN
    CREATE DATABASE [{database_name}]
    PRINT 'Database created successfully!'
END
ELSE
BEGIN
    PRINT 'Database already exists!'
END
""")

cursor.close()
connection.close()

print("Database creation process completed.")