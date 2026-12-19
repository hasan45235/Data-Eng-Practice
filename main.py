import pandas as pd 

customerId = [101, 102, 103, 104]
name = ["Ali", "Sarah", "John", "Emma"]
age = [22, 25, 28, 24]
price = [2200.30, 480.00, 2830.73, 8738.93]
city = ["Karachi", "Lahore", "Islamabad", "Karachi"]


df = pd.DataFrame({
    "customer_id":customerId,
    "name":name,
    "age":age,
    "price":price,
    "city":city
})

print(df)
