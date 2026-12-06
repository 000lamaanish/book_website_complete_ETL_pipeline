import pyodbc

# SQL Server connection settings
server = r"ANISH\SQLEXPRESS"
driver = "ODBC Driver 18 for SQL Server"

# Connection string
connection_string = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    "DATABASE=master;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

try:
    connection = pyodbc.connect(connection_string)

    print("Successfully connected to SQL Server!")

    cursor = connection.cursor()

    cursor.execute("SELECT @@VERSION")

    result = cursor.fetchone()

    print("\nSQL Server version:")
    print(result[0])

    cursor.close()
    connection.close()

    print("\nConnection closed successfully.")

except pyodbc.Error as e:
    print("Database connection failed:")
    print(e)