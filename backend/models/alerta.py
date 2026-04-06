from models.models_admin import db

class Alerta(db.Model):
    __tablename__ = 'alertas'
    id = db.Column(db.Integer, primary_key=True)
    mensaje = db.Column(db.String(255), nullable=False)
    tipo = db.Column(db.String(50), nullable=False) # info, warning, error
    fecha = db.Column(db.DateTime, nullable=False)
    leida = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            'id': self.id,
            'mensaje': self.mensaje,
            'tipo': self.tipo,
            'fecha': self.fecha.strftime('%Y-%m-%d %H:%M:%S') if self.fecha else None,
            'leida': self.leida
        }
