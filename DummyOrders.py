import json
import uuid
import random
import time

NUM_ORDERS = 50000
START_PRICE = 100.0
SPREAD = 5.0
MAX_QTY = 10.0
TICK = 0.1 
SIDES = ["BUY", "SELL"]
TYPES = ["LIMIT", "MARKET"]
TIFS = ["GTC", "IOC", "FOK"]  


def rnd(minv, maxv):
    return random.uniform(minv, maxv)

def tick_round(price):
    """Round price to nearest tick."""
    return round(round(price / TICK) * TICK, 2)

def random_price():
    p = START_PRICE + rnd(-SPREAD, SPREAD)
    return tick_round(p)

def random_qty():
    return round(rnd(0.1, MAX_QTY), 1)

orders = []


for i in range(NUM_ORDERS):
    order_type = random.choice(TYPES)
    side = random.choice(SIDES)
    quantity = random_qty()
    
    
    price = None if order_type == "MARKET" else random_price()
    
  
    if order_type == "MARKET":
        tif = "IOC"
    else:
        tif = random.choices(TIFS, weights=[80, 15, 5])[0]
    
    basic_ns = time.time_ns()
    ts =  basic_ns + random.randint(0, 10_000) * 1_000_000
    
    order = {
        "id": str(uuid.uuid4()),
        "timestamp": ts,
        "side": side,
        "type": order_type,
        "price": price,
        "qty": quantity,
        "tif": tif
    }
    
    orders.append(order)

with open("orders.json", "w") as f:
    json.dump(orders, f, indent=2)

print(f"Generated {NUM_ORDERS} dummy orders → orders.json")