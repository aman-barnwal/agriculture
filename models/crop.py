from datetime import datetime

from models import db


class Crop(db.Model):

    __tablename__ = "crops"

    id = db.Column(db.Integer, primary_key=True)

    crop_name = db.Column(db.String(100), nullable=False)

    quantity = db.Column(db.Integer, nullable=False)

    price = db.Column(db.Float, nullable=False)

    description = db.Column(db.Text)

    image = db.Column(db.String(255))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    seller_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )
