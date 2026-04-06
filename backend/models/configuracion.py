from .db import db
from datetime import datetime

class ConfiguracionSistema(db.Model):
    """Parámetros configurables del sistema"""
    __tablename__ = 'configuracion_sistema'
    id = db.Column(db.Integer, primary_key=True)
    clave = db.Column(db.String(100), nullable=False, unique=True)
    valor = db.Column(db.String(500), nullable=False)
    descripcion = db.Column(db.String(200))
    tipo = db.Column(db.String(50), default='texto')
    editable = db.Column(db.Boolean, default=True)
    actualizado_por = db.Column(db.Integer, db.ForeignKey('administrador.id'))
    actualizado_en = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "clave": self.clave,
            "valor": self.valor,
            "descripcion": self.descripcion,
            "tipo": self.tipo,
            "editable": self.editable,
            "actualizado_en": self.actualizado_en.isoformat() if self.actualizado_en else None
        }
