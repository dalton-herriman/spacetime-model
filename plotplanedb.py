import sqlite3
import itertools

# Settings
DB_FILE = "plot_points.db"
TABLE = "points"
T_VAL = 1.0
Z_VAL = 4.0
X_RANGE = (-10, 10)
Y_RANGE = (-10, 10)
STEP = 0.5  # smaller = denser

# Connect and create table
conn = sqlite3.connect(DB_FILE)
cur = conn.cursor()
cur.execute(f"""
    CREATE TABLE IF NOT EXISTS {TABLE} (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        t REAL NOT NULL,
        x REAL NOT NULL,
        y REAL NOT NULL,
        z REAL NOT NULL
    )
""")
# Helper: float range generator
def frange(start, stop, step):
    while start <= stop:
        yield round(start, 6)  # avoid FP noise
        start += step
# Generate grid of points
points = ((T_VAL, x, y, Z_VAL)
          for x, y in itertools.product(
              [i for i in frange(*X_RANGE, STEP)],
              [j for j in frange(*Y_RANGE, STEP)]
          ))

# Insert into DB
cur.executemany(f"INSERT INTO {TABLE} (t, x, y, z) VALUES (?, ?, ?, ?)", points)
conn.commit()
conn.close()


