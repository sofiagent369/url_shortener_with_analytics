# app/models.py
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String(1000), nullable=False)
    short = db.Column(db.String(6), unique=True, index=True, nullable=False)
    visits = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"URL('{self.original}', '{self.short}', {self.visits})"