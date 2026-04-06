from models.models_admin import db

class Configuracion(db.Model):
    __tablename__ = 'configuracion'
    id = db.Column(db.Integer, primary_key=True)
    nombre_sistema = db.Column(db.String(255), nullable=True)
    email_contacto = db.Column(db.String(255), nullable=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre_sistema': self.nombre_sistema,
            'email_contacto': self.email_contacto
        }
