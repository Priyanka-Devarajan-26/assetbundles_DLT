# import dlt
# # Creating a streaming table
# @dlt.table(
#     name="first_stream_table"
# )
# def first_stream_table():
#     df= spark.readStream.table("dltpractice.source.orders")
#     return df

# # Creating Materialized view
# @dlt.table(
#     name="first_mat_view"
# )
# def first_mat_view():
#     df=spark.read.table("dltpractice.source.orders")
#     return df

# #Creating View(not stored anywhere batch /stream view)
# #Create Batch View
# @dlt.view(
#     name="first_batch_view"
# )
# def first_batch_view():
#     df=spark.read.table("dltpractice.source.orders")
#     return df

# #Create Streaming View
# @dlt.view(
#     name="first_stream_view"
# )
# def first_stream_view():
#     df=spark.readStream.table("dltpractice.source.orders")
#     return df
