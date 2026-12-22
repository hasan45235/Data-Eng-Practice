import pandas as pd, numpy as np

# customerId = [101, 102, 103, 104]
# name = ["Ali", "Sarah", "John", "Emma"]
# age = [22, 25, 28, 24]
# price = [2200.30, 480.00, 2830.73, 8738.93]
# city = ["Karachi", "Lahore", "Islamabad", "Karachi"]


# df = pd.DataFrame({
#     "customer_id":customerId,
#     "name":name,
#     "age":age,
#     "price":price,
#     "city":city
# })

# print(df)




# order01 = {
#     "order_id": 501,
#     "customer": "Ali",
#     "amount": 2500,
#     "status": "completed"
# }


# order02 = {
#     "order_id": 502,
#     "customer": "Azlan",
#     "amount": 736,
#     "status": "pending"
# }

# order03 = {
#     "order_id": 503,
#     "customer": "Bazil",
#     "amount": 2000,
#     "status": "cancelled"
# }
# order04 = {
#     "order_id": 504,
#     "customer": "Kamran",
#     "amountt": 950,
#     "status": "completed"
# }

# all_orders = [order01, order02, order03, order04]



# df = pd.DataFrame(all_orders)

# print(df)



# employees = [
#     [1, "Ahmed", 45000, "IT"],
#     [2, "Sara", 55000, "HR"],
#     [3, "Bilal", 60000, "IT"],
#     [4, "Ayesha", 50000, "Finance"]
# ]

# df = pd.DataFrame(employees, columns=["employee_id", "name", "salary", "depart"])

# print(df)


# employees = [
#     (1, "Ahmed", 45000, "IT"),
#     (2, "Sara", 55000, "HR"),
#     (3, "Bilal", 60000, "IT"),
#     (4, "Ayesha", 50000, "Finance")
# ]


# df = pd.DataFrame(employees, columns=["employee_id", "name", "salary", "depart"])

# print(df)

# df = pd.read_csv("employees.csv")

# print(df)
# print(df.dtypes)
# print(df.shape)

# df.to_csv("new_employees.csv")


# df = pd.read_json("products.json")

# print(df.dtypes)

# df.to_json("new_products.json")


rng = np.random.default_rng(42)

# n = 10
# cities = ["Karachi", "Lahore", "Islamabad"]

# df = pd.DataFrame({
#     "customer_id":np.arange(1,n+1),
#     "age": rng.integers(18,60,n),
#     "city": rng.choice(cities,n),
#     "total_spent": rng.gamma(50,500,n)
# })



# print(df)




rng = np.random.default_rng(42)

n = 100000

statuses = ["Completed", "Pending", "Cancelled"]

df = pd.DataFrame({
    "order_id": np.arange(1, n + 1),
    "customer_id":rng.integers(1,20000+1,n),
    "product_id":rng.integers(1,500+1,n),
    "quantity": rng.integers(1,10+1,n),
    "unit_price": rng.gamma(10,500,n),
    "order_status": rng.choice(statuses,n,p=[0.8, 0.1, 0.1]),
    "order_date": pd.to_datetime("01-01-2026") + pd.to_timedelta(rng.integers(1,(60*60*24*365),n),unit="s")
})


df["total_amount"] = df["quantity"] * df["unit_price"]

df.to_csv("ecommerce_data.csv",index="False")


# print(df.to_csv("ecommerce_data.csv"))

