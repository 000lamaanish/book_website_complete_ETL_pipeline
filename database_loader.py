
import pandas as pd
import pyodbc

# 1. Load cleaned data
df = pd.read_csv("data/processed/books_cleaned.csv")

print("Records loaded from CSV:", len(df))

# 2. SQL Server connection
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

print("Successfully connected to SQL Server!")

try:
    # 3. Prepare records
    records = list(
        df[["title", "price", "rating", "availability", "product_url"]]
        .itertuples(index=False, name=None)
    )

    print("Records prepared:", len(records))

    # 4. Create staging table
    cursor.execute("""
    CREATE TABLE #Books_Staging (
        title NVARCHAR(500),
        price DECIMAL(10,2),
        rating INT,
        availability NVARCHAR(100),
        product_url NVARCHAR(500)
    )
    """)

    print("Staging table created!")

    # 5. Insert into staging table
    staging_insert_query = """
    INSERT INTO #Books_Staging
    (title, price, rating, availability, product_url)
    VALUES (?, ?, ?, ?, ?)
    """

    cursor.executemany(staging_insert_query, records)

    print("Records loaded into staging:", len(records))

    # 6. UPSERT using MERGE
    merge_query = """
    MERGE dbo.Books AS target
    USING #Books_Staging AS source
    ON target.product_url = source.product_url

    WHEN MATCHED THEN
        UPDATE SET
            target.title = source.title,
            target.price = source.price,
            target.rating = source.rating,
            target.availability = source.availability

    WHEN NOT MATCHED BY TARGET THEN
        INSERT (title, price, rating, availability, product_url)
        VALUES (
            source.title,
            source.price,
            source.rating,
            source.availability,
            source.product_url
        );
    """

    cursor.execute(merge_query)

    # 7. Commit transaction
    connection.commit()

    print("UPSERT completed successfully!")

    # 8. Verify database
    cursor.execute("SELECT COUNT(*) FROM dbo.Books")
    total_records = cursor.fetchone()[0]

    print("Total records after UPSERT:", total_records)

    cursor.execute("""
    SELECT TOP 5 id, title, price, rating
    FROM dbo.Books
    ORDER BY id
    """)

    print("\nSample records:")

    for row in cursor.fetchall():
        print(row)

except Exception as e:

    connection.rollback()

    print("Database operation failed:", e)
    print("Transaction rolled back.")

finally:

    cursor.close()
    connection.close()

    print("Database connection closed.")
