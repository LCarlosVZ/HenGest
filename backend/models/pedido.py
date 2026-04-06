from .db import db
from datetime import datetime

class Pedido(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    
    # Llave foránea al avicultor (cliente)
    cliente_id = db.Column(db.Integer, db.ForeignKey('avicultor.id'), nullable=False)
    
    # Llave foránea al producto
    producto_id = db.Column(db.Integer, db.ForeignKey('producto.id'), nullable=False)
    
    # Llave foránea directa al proveedor para optimización y seguridad
    proveedor_id = db.Column(db.Integer, db.ForeignKey('proveedor.id'), nullable=False)
    
    cantidad = db.Column(db.Integer, nullable=False, default=1)
    estado = db.Column(db.String(20), default='pendiente') # pendiente, aprobado, rechazado
    
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_actualizacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relaciones para to_dict
    avicultor = db.relationship('Avicultor', backref='pedidos')
    producto = db.relationship('Producto', backref='pedidos')

    def to_dict(self):
        return {
            "id": self.id,
            "cliente_id": self.cliente_id,
            "cliente_nombre": self.avicultor.nombre if self.avicultor else "Desconocido",
            "producto_id": self.producto_id,
            "producto_nombre": self.producto.nombre if self.producto else "Desconocido",
            "proveedor_id": self.proveedor_id,
            "cantidad": self.cantidad,
            "estado": self.estado,
            "fecha_creacion": self.fecha_creacion.isoformat() if self.fecha_creacion else None,
            "fecha_actualizacion": self.fecha_actualizacion.isoformat() if self.fecha_actualizacion else None
        }
