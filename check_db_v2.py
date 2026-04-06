from backend.app import app
from backend.models import db, Producto, Proveedor

def check():
    with app.app_context():
        try:
            total_productos = Producto.query.count()
            print(f"Total productos en DB: {total_productos}")
            
            ultimos = Producto.query.order_by(Producto.id.desc()).limit(5).all()
            for p in ultimos:
                prov = Proveedor.query.get(p.proveedor_id)
                print(f"ID: {p.id}, Nombre: {p.nombre}, Proveedor: {prov.nombre if prov else 'N/A'} (ID: {p.proveedor_id}), Precio: {p.precio}")
        except Exception as e:
            print(f"Error consultando productos: {e}")

if __name__ == "__main__":
    check()
