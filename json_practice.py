orders = [
    {
        "order_id": 101,
        "customer": {
            "name": "Ali",
            "city": "Karachi"
        },
        "items": [
            {"product": "Laptop", "price": 80000, "qty": 1},
            {"product": "Mouse", "price": 1500, "qty": 2}
        ],
        "paid": True
    },
    {
        "order_id": 102,
        "customer": {
            "name": "Sara",
            "city": "Lahore"
        },
        "items": [
            {"product": "Keyboard", "price": 3000, "qty": 1}
        ],
        "paid": False
    },
    {
        "order_id": 103,
        "customer": {
            "name": "John",
            "city": "Islamabad"
        },
        "items": [
            {"product": "Monitor", "price": 25000, "qty": 1},
            {"product": "Mouse", "price": 1500, "qty": 1}
        ],
        "paid": True
    }
]

import json

# with open("data.json","w") as f:
#     json.dump(orders,f,indent=4,ensure_ascii=False)


# with open("data.jsonl","w") as f:
#     for rec in orders:
#         f.write(json.dumps(rec) + "\n")

path = "data.json"


with open(path,"r") as f:
    loaded_data = json.load(f)
    for rec in loaded_data:
        if(rec["order_id"] == 102):
            print(rec)
