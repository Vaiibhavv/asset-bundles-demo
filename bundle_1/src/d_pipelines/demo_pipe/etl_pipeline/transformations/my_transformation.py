import dlt

@dlt.table
def tranf():
    return spark.range(10)