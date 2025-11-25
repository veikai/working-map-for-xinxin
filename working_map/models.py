from enum import IntEnum
from sqlalchemy import Enum
from .db import db


class PointType(IntEnum):
    Hospital = 1
    Store = 2


class Point(db.Model):
    __tablename__ = 'point'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    address = db.Column(db.String)
    lat = db.Column(db.Float)
    lng = db.Column(db.Float)
    type = db.Column(Enum(PointType))
