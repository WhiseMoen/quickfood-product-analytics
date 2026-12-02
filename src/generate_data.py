import pandas as pd
import numpy as np
from src.config import engine


SEED = 42
N_USERS = 500
N_ORDERS = 1500
N_ACTIVE_USERS = 360
CITIES = ['Москва','Санкт-Петербург','Казань','Екатеринбург']
CITY_PROBS = [0.5, 0.25, 0.15, 0.1]

start = np.datetime64("2026-01-01")
end = np.datetime64("2026-12-31")

days = int((end - start) / np.timedelta64(1, "D"))

rng = np.random.default_rng(SEED)

def generate_users() -> pd.DataFrame:
    random_dates = start + rng.integers(0, days, size=N_USERS).astype("timedelta64[D]")
    random_cities = rng.choice(CITIES, size=N_USERS, p=CITY_PROBS)
    users = pd.DataFrame({'user_id': range(1, N_USERS + 1),
                'city': random_cities,
                'signup_date': random_dates})
    return users

def generate_orders(users: pd.DataFrame) -> pd.DataFrame:
    active_users = rng.choice(users['user_id'], size=N_ACTIVE_USERS, replace=False)
    order_user_ids = rng.choice(active_users, size=N_ORDERS)

    signup_map = users.set_index('user_id')['signup_date']
    base_dates = pd.Series(order_user_ids).map(signup_map)
    order_dates = (
        base_dates + rng.integers(0, 60, size=N_ORDERS).astype('timedelta64[D]')
    ).clip(upper=end)

    orders = pd.DataFrame({
        'order_id': range(1, N_ORDERS + 1),
        'user_id': order_user_ids,
        'amount': rng.normal(loc=1800, scale=500, size=N_ORDERS).round(2).clip(min=450),
        'order_date': order_dates,
    })
    return orders

if __name__ == "__main__":
    users = generate_users()
    orders = generate_orders(users)
    users.to_sql('users', con=engine, if_exists='replace', index=False)
    orders.to_sql('orders', con=engine, if_exists='replace', index=False)
    print(len(users))
    print(len(orders))
    print(orders['user_id'].nunique())
