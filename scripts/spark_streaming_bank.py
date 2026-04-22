from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

spark = SparkSession.builder \
    .appName("BankFraudStreaming") \
    .getOrCreate()

schema = StructType([
    StructField("transaction_id", StringType()),
    StructField("amount", DoubleType()),
    StructField("type", StringType()),
    StructField("account_id", StringType()),
    StructField("timestamp", StringType())
])

df = spark.readStream \
    .schema(schema) \
    .json("stream_data")

# convert timestamp
df = df.withColumn("timestamp", to_timestamp("timestamp"))

# ✅ TAMBAHKAN STATUS DI SINI (SEBELUM WRITE)
df = df.withColumn(
    "status",
    when(col("amount") > 8000, "FRAUD").otherwise("NORMAL")
)

# WRITE STREAM
df.writeStream \
    .format("parquet") \
    .option("path", "stream_data/realtime_output") \
    .option("checkpointLocation", "stream_data/checkpoint") \
    .start() \
    .awaitTermination()