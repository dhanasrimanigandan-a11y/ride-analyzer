import csv
import os
import random
from datetime import datetime, timedelta

random.seed(42)
ZONES = ["Sholinganallur", "Velachery", "T Nagar", "Guindy", "Anna Nagar", "Adyar", "Tambaram"]
HOURS = list(range(24))
# morning (8-10) and evening (17-20) peaks
WEIGHTS = [8 if h in (8, 9, 10, 17, 18, 19, 20) else 1 if h < 6 else 3 for h in HOURS]
START = datetime(2026, 11, 2)


def trip(when=None, km=None, fare=None, cancelled=None, rating=None):
    if when is None:
        when = START + timedelta(days=random.randrange(7), hours=random.choices(HOURS, WEIGHTS)[0],
                                 minutes=random.randrange(60))
    if km is None:
        km = round(random.uniform(2, 18), 1)
    if cancelled is None:
        cancelled = "Yes" if random.random() < (0.18 if when.hour in (18, 19) else 0.08) else "No"
    if fare is None:
        fare = 0 if cancelled == "Yes" else round((40 + 14 * km) * random.uniform(0.9, 1.15), 2)
    if rating is None:
        rating = "" if cancelled == "Yes" or random.random() < 0.08 else random.choices(
            [1, 2, 3, 4, 5], [4, 6, 15, 35, 40])[0]
    return [random.choice(ZONES), random.choice(ZONES), when.strftime("%Y-%m-%d %H:%M"),
            km, fare, rating, cancelled]


rows = [trip() for _ in range(600)]
rows.append(trip(START.replace(hour=23, minute=55), 32.5, 510, "No", 4))  # crosses midnight
rows.append(trip(km=5.0, fare=80, cancelled="Yes"))                       # cancelled with fare
rows += [trip(km=0, fare=50, cancelled="No") for _ in range(4)]           # distance 0
for _ in range(5):                                                        # fare outliers
    km = round(random.uniform(2, 6), 1)
    rows.append(trip(km=km, fare=round(km * 120, 2), cancelled="No"))
rows.sort(key=lambda r: r[2])

folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(folder, exist_ok=True)
with open(os.path.join(folder, "trips.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["trip_id", "pickup_zone", "drop_zone", "start_time",
                     "distance_km", "fare", "rating", "cancelled"])
    writer.writerows([f"T{i:04d}"] + r for i, r in enumerate(rows, 1))
print(f"Wrote {len(rows)} rows")
