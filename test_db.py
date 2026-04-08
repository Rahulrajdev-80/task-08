import mysql.connector

try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="2003",
        database="expense_db",
        auth_plugin='mysql_native_password'
    )
    print("✅ Connected Successfully")
except Exception as e:
    print("❌ Error:", e)