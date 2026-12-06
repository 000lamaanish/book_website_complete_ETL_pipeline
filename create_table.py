import pyodbc

server = r"ANISH\SQLEXPRESS"
driver = "ODBC Driver 18 for SQL Server"

connection_string = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    "DATABASE=BooksETL_DB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

connection = pyodbc.connect(connection_string)

cursor = connection.cursor()

cursor.execute("""
IF OBJECT_ID('dbo.Books', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Books (
        id INT IDENTITY(1,1) PRIMARY KEY,
        title NVARCHAR(500) NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        rating INT NOT NULL,
        availability NVARCHAR(100),
        product_url NVARCHAR(500) NOT NULL UNIQUE
    )
END
""")

connection.commit()

print("Books table created successfully!")

cursor.close()
connection.close()