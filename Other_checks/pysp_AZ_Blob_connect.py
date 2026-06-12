from pyspark.sql import SparkSession
from pyspark.sql.functions import from_csv, from_json
from pyspark.sql.types import StructType, StructField ,StringType
from pyspark.sql.functions import col 

from dotenv import load_dotenv
import os

load_dotenv()

def get_simple_spark():
    # spark = SparkSession.builder \
    #     .appName("Test") \
    #     .getOrCreate()
    spark = (
        SparkSession.builder
        .appName("Test") \
        .master("local[*]")        
        .config(
            "spark.jars.packages",
            ",".join([
                "org.apache.hadoop:hadoop-azure:3.4.2",
                # "com.azure:azure-storage-blob:12.25.0",
                # "com.azure:azure-identity:1.10.4",
                # "com.azure:azure-core:1.45.0"
            ])
        )
        .config("spark.local.dir", "C:/app/tmp") \
        .getOrCreate()
    )    
    return spark  


spark = get_simple_spark()

def read_azblob():
    try:
        print("connecting to azure blob")
  
        key = os.getenv("AZ_BLOB_KEY")
        spark.conf.set(
            "fs.azure.account.key.csb100320009a39f4a9.blob.core.windows.net",    
            key
        )
        print("connected to azure blob")

        df = spark.read.csv(
            "wasbs://testcontainer@csb100320009a39f4a9.blob.core.windows.net/emp.csv"
            # "abfss://testcontainer@csb100320009a39f4a9.blob.core.windows.net/emp.csv"
        )
        print("read file")
        # df2 = spark.write.csv(
        #     "wasbs://testcontainer@csb100320009a39f4a9.blob.core.windows.net/emp2.csv"
        #     # "abfss://testcontainer@csb100320009a39f4a9.blob.core.windows.net/emp.csv"
        # )

        # spark.conf.set(
        # "fs.azure.account.key.csb100320009a39f4a9.blob.core.windows.net",    
        # key
        # )

        
        df.show()
        # df_local = df.collect() 
        # df_to_write = spark.createDataFrame(df_local, schema=df.schema)

        # df.coalesce(1).write \
        # .mode("overwrite") \
        # .format("csv") \
        # .option("header", "true") \
        # .save("wasbs://testcontainer@csb100320009a39f4a9.blob.core.windows.net/test")        
        
        # print("wrote file")

        



    except Exception as e:
        print("Error reading from Azure Blob Storage:", e)

read_azblob()