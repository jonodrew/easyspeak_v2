from flask_login import UserMixin

from extensions import db


class User(UserMixin, db.Model):
    pass


class Role(db.Model):
    pass


class Meeting(db.Model):
    pass


class Speech(db.Model):
    pass


class Workbook(db.Model):
    pass
