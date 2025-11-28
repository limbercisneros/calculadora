from models.db import db
from datetime import datetime

class History(db.Model):
    __tablename__ = "historial"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    operacion = db.Column(db.String(300), nullable=False)
    resultado = db.Column(db.String(200), nullable=False)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
