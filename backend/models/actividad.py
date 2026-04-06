from .db import db
from datetime import datetime

class LogActividad(db.Model):
    """Registro de actividad del sistema"""
    __tablename__ = 'log_actividad'
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('administrador.id'), nullable=True)
    usuario_nombre = db.Column(db.String(120))
    accion = db.Column(db.String(100), nullable=False)
    entidad = db.Column(db.String(50))
    entidad_id = db.Column(db.Integer)
    detalle = db.Column(db.Text)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(200))
    fecha = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "usuario": self.usuario_nombre or "Sistema",
            "accion": self.accion,
            "entidad": self.entidad,
            "detalle": self.detalle,
            "fecha": self.fecha.isoformat()
        }
