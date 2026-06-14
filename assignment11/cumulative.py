import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.data as pldata


# Task 2
# connecting to the db
with sqlite3.connect("../db/lesson.db") as conn:

    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    query = """
    SELECT l.order_id, sum(l.quantity * p.price) as total_price
    FROM line_items l 
    JOIN products p ON l.product_id = p.product_id
    JOIN orders o ON l.order_id = o.order_id
    GROUP BY o.order_id
    """

    df = pd.read_sql_query(query, conn)
    df['cumulative'] = df['total_price'].cumsum()
    
    # Line Plot
    df.plot(x="order_id", y=["cumulative"], kind="line", title="Cumulative revenue over time")
    plt.show()


# Task 3
# visualization with plotly
df = pldata.wind(return_type='pandas')

# data cleaning
df_cleaned = df.copy()
df_cleaned['strength'] = df['strength'].str.replace(r'\D+', '', regex=True)
df_cleaned['strength'] = df_cleaned['strength'].astype(int)

print(df_cleaned)

fig = px.scatter(df_cleaned, x='strength', y='frequency', color='direction',
                 title="Wind data, strengh vs frequency", hover_data=["direction"])
fig.write_html("wind.html", auto_open=True)

