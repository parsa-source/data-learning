print("hello")

import pandas as pd
print(pd.__version__)

import sqlite3
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE t (name TEXT, age INTEGER)")
con.execute("INSERT INTO t VALUES ('Ali', 22)")
print(con.execute("SELECT * FROM t").fetchall())