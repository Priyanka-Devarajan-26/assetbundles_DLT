import dlt

#Customers Expectations
customers_rules={
    "rule_1":"customer_id IS NOT NULL",
    "rule_2":"customer_name IS NOT NULL"
}
#Ingesting customers
@dlt.table(
    name="customers_stg"
)
@dlt.expect_all_or_drop(customers_rules)
def products_stg():
    df = spark.readStream.table("dltpractice.source.customers")
    return df
    

