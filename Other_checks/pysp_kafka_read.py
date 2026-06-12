from pyspark.sql import SparkSession
from pyspark.sql.functions import from_csv, from_json
from pyspark.sql.types import StructType, StructField ,StringType
from pyspark.sql.functions import col 
import os


# os.environ["HADOOP_HOME"] = r"C:\\app\\hadoop"
# os.environ["SPARK_LOCAL_DIRS"] = r"C:\app\tmp"
# os.environ["SPARK_LOCAL_HOSTNAME"]  = "localhost"

ord_schema = StructType([
    StructField("orderId", StringType(), True),
    StructField("amount", StringType(), True)
])

def get_simple_spark():
    spark = SparkSession.builder \
        .appName("Test") \
        .getOrCreate()
 
    return spark  

def get_spark():
    spark = (
        SparkSession.builder
        .appName("KafkaTest")
        .master("local[*]") \
        .config(
            "spark.jars.packages",
            "org.apache.spark:spark-sql-kafka-0-10_2.13:4.1.1"
        )
        .getOrCreate()
    )
    return spark

spark = get_spark()

def print_vars():
    # print("PySpark:", pyspark.__version__)
    # print("Spark:", spark.version)
    # print("spark.sparkContext.master" , spark.sparkContext.master)
    # print( "spark.jars.packages" , spark.sparkContext.getConf().get("spark.jars.packages"))
    spark.range(15).show()
    print( "count" , spark.range(5).count() )
    x = spark.range(5).collect()
    print ( "x is " , x )

# # df = spark.createDataFrame([
# #     ("Max", 25),
# #     ("Anna", 30)
# # ], ["name", "alter"])

# print("reading")
# print(spark._jvm.org.apache.hadoop.util.VersionInfo.getVersion())

# schema = StructType() \
#     .add("orderId", StringType()) \
#     .add("amount", StringType())
# print("ok so far so good")



def test_parquet():
    try:
        print("write test parquet")
        # spark.range(1).write.mode("overwrite").parquet("c:/app/tmp/test")
        spark.range(5).write.mode("overwrite").csv("c:/app/tmp/csvtest")
    except Exception as e:
        print("Error writing to parquet:", e)

# print_vars()
# test_parquet()
print ( "**********************************")

def check_messages () :
    while True:
        print ( "In loop" )
        df = spark.readStream \
            .format("kafka") \
            .option("kafka.bootstrap.servers", "localhost:9092") \
            .option("subscribe", "orders") \
            .option("startingOffsets", "latest") \
            .load()

        # csv_schema = "name STRING, age INT"
        sample="""
            {"orderId": "string", "amount": "string"}
            """
        #{"orderId": "121", "amount": "56"}
        
        schema = spark.read.json(
            spark.sparkContext.parallelize([sample])
        ).schema

        # csv_df = df.selectExpr("CAST(value AS STRING)") \
        #         .select(from_csv(col("value"), csv_schema).alias("data")) \
        #         .select("data.*")    

        json_df = df.selectExpr("CAST(value AS STRING)") \
            .select(from_json(col("value"), ord_schema).alias("data")) \
            .select("data.*")
        
        # query = json_df.writeStream \
        #     .format("console") \
        #     .option("checkpointLocation", "c:/app/spark_writes/ckpt/orders_json") \
        #     .outputMode("append") \
        #     .start()

        query = (
            json_df.writeStream
            .format("csv")
            .option("path", "c:/app/output/orders")
            .option("checkpointLocation", "c:/app/checkpoints/orders")
            .option("header", "true")
            .outputMode("append")
            .start()
        )

        query.awaitTermination()

check_messages()

#     # print ( "count is " , json_df.count() )

# query.awaitTermination()


# df.writeStream \
#     .format("console") \
#     .option("checkpointLocation", "/tmp/chk") \
#     .start()

# while True :
#     df = spark.read \
#     .format("kafka") \
#     .option("kafka.bootstrap.servers", "localhost:9092") \
#     .option("subscribe", "orders") \
#     .option("endingOffsets", "latest") \
#     .load()

# print ( df.count() )

