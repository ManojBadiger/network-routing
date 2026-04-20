from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Node(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)

class Edge(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    source_id = db.Column(db.Integer, db.ForeignKey('node.id'), nullable=False)
    destination_id = db.Column(db.Integer, db.ForeignKey('node.id'), nullable=False)
    latency = db.Column(db.Float, nullable=False)

class RouteHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(100))
    destination = db.Column(db.String(100))
    total_latency = db.Column(db.Float)
    path = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
