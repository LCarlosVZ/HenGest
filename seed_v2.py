from backend.app import app
from backend.models import db, Administrador, Proveedor, Avicultor, Veterinario, Producto, Pedido
from werkzeug.security import generate_password_hash
from datetime import datetime

# Ejecutar dentro del contexto de la app
def seed():
    with app.app_context():
        print("Drogueando base de datos y recreando...")
        db.drop_all()
        db.create_all()
        
        # 1. Administrador Inicial
        admin = Administrador(
            nombre="Admin HENGEST",
            correo="admin@hengest.com",
            password=generate_password_hash("admin123"),
            estado="activo"
        )
        db.session.add(admin)
        
        # 2. Proveedor Inicial
        proveedor = Proveedor(
            nombre="Proveedor Avícola S.A.",
            contacto="Juan Alimentos",
            direccion="Zona Industrial Calle 5",
            calificacion=5,
            correo="proveedor@hengest.com",
            password=generate_password_hash("proveedor123")
        )
        db.session.add(proveedor)
        db.session.flush() # Para obtener el ID
        
        # 3. Avicultor (Cliente)
        avicultor = Avicultor(
            nombre="Carlos Avicultor",
            cedula="10203040",
            telefono="3001234567",
            correo="avicultor@hengest.com",
            password=generate_password_hash("avicultor123"),
            lote_asignado="Lote A-1",
            estado="activo"
        )
        db.session.add(avicultor)
        db.session.flush()
        
        # 4. Productos para el proveedor
        p1 = Producto(
            nombre="Alimento Iniciador",
            descripcion="Bulto 50kg para pollitos semana 1-3",
            precio=125000.0,
            proveedor_id=proveedor.id
        )
        p2 = Producto(
            nombre="Bebedero Automático",
            descripcion="Capacidad 5 litros, plástico reforzado",
            precio=45000.0,
            proveedor_id=proveedor.id
        )
        db.session.add_all([p1, p2])
        db.session.flush()
        
        # 5. Pedido inicial (recibido por el proveedor)
        pedido = Pedido(
            cliente_id=avicultor.id,
            producto_id=p1.id,
            proveedor_id=proveedor.id,
            cantidad=10,
            estado="pendiente"
        )
        db.session.add(pedido)
        
        db.session.commit()
        print("Base de datos sembrada con éxito.")

if __name__ == "__main__":
    seed()
