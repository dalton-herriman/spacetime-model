import sqlite3
import numpy as np
import matplotlib.pyplot as plt


def plot_events_from_db(db_path: str):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT t, x, y, z FROM points")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No points found in database.")
        return

    data = np.array(rows)
    t_vals, x_vals, y_vals, z_vals = data.T

    from mpl_toolkits.mplot3d import Axes3D  # Ensure 3D plotting is enabled
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    sc = ax.scatter(x_vals, y_vals, z_vals, c=t_vals, cmap='viridis')
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_zlabel('z')
    plt.title('Events from plot_points.db (color = t)')
    fig.colorbar(sc, ax=ax, label='t')
    plt.show()

# Example usage:
plot_events_from_db("plot_points.db")