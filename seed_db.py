import sqlite3
from werkzeug.security import generate_password_hash

DB_PATH = 'backend/instance/proveedores.db'

def setup_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 1. Asegurar columnas para Proveedor
    try:
        cursor.execute("ALTER TABLE proveedor ADD COLUMN correo VARCHAR(120)")
    except Exception as e: print(f"Proveedor correo: {e}")
    try:
        cursor.execute("ALTER TABLE proveedor ADD COLUMN password VARCHAR(200)")
    except Exception as e: print(f"Proveedor password: {e}")
    
    # 2. Asegurar columnas para Avicultor
    try:
        cursor.execute("ALTER TABLE avicultor ADD COLUMN correo VARCHAR(120)")
    except Exception as e: print(f"Avicultor correo: {e}")
    try:
        cursor.execute("ALTER TABLE avicultor ADD COLUMN password VARCHAR(200)")
    except Exception as e: print(f"Avicultor password: {e}")
    
    # 3. Asegurar columnas para Veterinario
    try:
        cursor.execute("ALTER TABLE veterinario ADD COLUMN correo VARCHAR(120)")
    except Exception as e: print(f"Veterinario correo: {e}")
    try:
        cursor.execute("ALTER TABLE veterinario ADD COLUMN password VARCHAR(200)")
    except Exception as e: print(f"Veterinario password: {e}")
    
    conn.commit()

    # 4. Sembrar datos si están vacíos
    pass_hash = generate_password_hash("123456")
    
    # Proveedores
    cursor.execute("SELECT COUNT(*) FROM proveedor")
    if cursor.fetchone()[0] == 0:
        print("Sembrando proveedores...")
        proveedores = [
            ("Proveedor 1", "Juan Pérez", "Calle 123", 5, "proveedor1@ejemplo.com", pass_hash),
            ("Proveedor 2", "Ana López", "Av Principal 45", 4, "proveedor2@ejemplo.com", pass_hash)
        ]
        cursor.executemany("INSERT INTO proveedor (nombre, contacto, direccion, calificacion, correo, password) VALUES (?,?,?,?,?,?)", proveedores)
    
    # Avicultores
    cursor.execute("SELECT COUNT(*) FROM avicultor")
    if cursor.fetchone()[0] == 0:
        print("Sembrando avicultores...")
        avicultores = [
            ("Carlos Ruiz", "102030", "3001234567", "avicultor1@ejemplo.com", pass_hash, "Lote A", "activo", "5 años"),
            ("María García", "405060", "3109876543", "avicultor2@ejemplo.com", pass_hash, "Lote B", "activo", "3 años")
        ]
        cursor.executemany("INSERT INTO avicultor (nombre, cedula, telefono, correo, password, lote_asignado, estado, experiencia) VALUES (?,?,?,?,?,?,?,?)", avicultores)
        
    # Veterinarios
    cursor.execute("SELECT COUNT(*) FROM veterinario")
    if cursor.fetchone()[0] == 0:
        print("Sembrando veterinarios...")
        veterinarios = [
            ("Dr. Pedro Soler", "708090", "3201112233", "veterinario1@ejemplo.com", pass_hash, "Aviar", "activo"),
            ("Dra. Elena Sanz", "908070", "3154445566", "veterinario2@ejemplo.com", pass_hash, "Nutrición", "activo")
        ]
        cursor.executemany("INSERT INTO veterinario (nombre, cedula, telefono, correo, password, especialidad, estado) VALUES (?,?,?,?,?,?,?)", veterinarios)

    conn.commit()
    conn.close()
    print("Base de datos actualizada y sembrada con éxito.")

if __name__ == "__main__":
    setup_db()
