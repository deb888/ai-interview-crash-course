"""SQL, data & cloud: real SQL on in-memory SQLite (stdlib).

Run: python3 demo.py
"""
import sqlite3

SETUP = """
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, tier TEXT);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER,
                     amount REAL, status TEXT);
INSERT INTO customers VALUES (1, 'Asha', 'gold'), (2, 'Ben', 'silver'),
                             (3, 'Cara', 'gold'), (4, 'Dan', 'bronze');
INSERT INTO orders VALUES
  (101, 1, 120.0, 'paid'), (102, 1, 80.0, 'paid'), (103, 1, 45.0, 'refunded'),
  (104, 2, 200.0, 'paid'), (105, 2, 30.0, 'paid'),
  (106, 3, 500.0, 'paid'), (107, 3, 60.0, 'refunded'),
  (108, 4, 15.0, 'paid');
"""


def q(conn, sql):
    return conn.execute(sql).fetchall()


if __name__ == "__main__":
    conn = sqlite3.connect(":memory:")
    conn.executescript(SETUP)

    # 1. JOIN + GROUP BY + HAVING: gold customers with > $100 paid total.
    rows = q(conn, """
        SELECT c.name, SUM(o.amount) AS total
        FROM customers c JOIN orders o ON o.customer_id = c.id
        WHERE o.status = 'paid' AND c.tier = 'gold'
        GROUP BY c.name HAVING total > 100
        ORDER BY total DESC""")
    print("gold customers, paid total > 100:", rows)
    assert rows == [("Cara", 500.0), ("Asha", 200.0)]

    # 2. LEFT JOIN: every customer, even with no paid orders (none here,
    # but the shape is the point) + COUNT.
    rows = q(conn, """
        SELECT c.name, COUNT(o.id) FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.id AND o.status = 'paid'
        GROUP BY c.name ORDER BY c.id""")
    print("paid order counts:", rows)
    assert rows == [("Asha", 2), ("Ben", 2), ("Cara", 1), ("Dan", 1)]

    # 3. Window function: top 2 orders per customer by amount.
    rows = q(conn, """
        SELECT customer_id, id, amount FROM (
          SELECT customer_id, id, amount,
                 ROW_NUMBER() OVER (PARTITION BY customer_id
                                    ORDER BY amount DESC) AS rn
          FROM orders)
        WHERE rn <= 2 ORDER BY customer_id, rn""")
    print("top 2 orders per customer:", rows)
    assert rows[0] == (1, 101, 120.0) and len(rows) == 7

    # 4. CTE: average paid order, then customers above it.
    rows = q(conn, """
        WITH avg_paid AS (SELECT AVG(amount) AS a FROM orders
                          WHERE status = 'paid')
        SELECT id, amount FROM orders, avg_paid
        WHERE status = 'paid' AND amount > a ORDER BY amount DESC""")
    print("paid orders above average:", rows)
    assert rows[0] == (106, 500.0)
    print("All asserts passed.")
