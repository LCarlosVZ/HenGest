from .db import db
from datetime import datetime

class AlertaSistema(db.Model):
    """Alertas automáticas por inconsistencias"""
    __tablename__ = 'alerta_sistema'
    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(50), nullable=False)
    titulo = db.Column(db.String(200), nullable=False)
    mensaje = db.Column(db.Text, nullable=False)
    entidad = db.Column(db.String(50))
    entidad_id = db.Column(db.Integer)
    leida = db.Column(db.Boolean, default=False)
    resuelta = db.Column(db.Boolean, default=False)
    creada_en = db.Column(db.DateTime, default=datetime.utcnow)
    resuelta_en = db.Column(db.DateTime)

    def to_dict(self):
        return {
            "id": self.id,
            "tipo": self.tipo,
            "titulo": self.titulo,
            "mensaje": self.mensaje,
            "entidad": self.entidad,
            "leida": self.leida,
            "resuelta": self.resuelta,
            "creada_en": self.creada_en.isoformat()
        }
