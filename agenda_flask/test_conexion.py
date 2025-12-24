from config import conexion

try:
    conn = conexion()
    print("✅ Conexión exitosa a MySQL")
    conn.close()
except Exception as e:
    print("❌ Error:", e)
