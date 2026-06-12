from databricks import sql
import pandas as pd

from dotenv import load_dotenv
import os

load_dotenv()

# 1. Define your connection variables
SERVER_HOSTNAME = "dbc-3b3d0e32-a47f.cloud.databricks.com"
HTTP_PATH = "/sql/1.0/warehouses/11c189cd9a46e89f"
ACCESS_TOKEN = os.getenv( "DATABRICKS_TOKEN" )


# 2. Establish the connection
with sql.connect(
    server_hostname=SERVER_HOSTNAME,
    http_path=HTTP_PATH,
    access_token=ACCESS_TOKEN
) as connection:

    # 3. Open a cursor to execute SQL
    with connection.cursor() as cursor:
        
        # Replace with your actual catalog, schema (database), and table name
        query = "SELECT * FROM sales.sales.product LIMIT 100"
        
        print("Executing query on Databricks...")
        cursor.execute(query)
        
        # 4. Fetch the results
        result = cursor.fetchall()
        
        # 5. Optional: Convert to a local Pandas DataFrame for easy viewing
        column_names = [desc[0] for desc in cursor.description]
        df = pd.DataFrame(result, columns=column_names)

# View your data locally
print("\nData successfully retrieved:")
print(df.head())