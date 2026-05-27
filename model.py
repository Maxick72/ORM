import sqlalchemy as sq
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()

class Publisher (Base):
    __tablename__  = 'publisher'
    id = sq.Column(sq.Integer, primary_key=True)
    name=sq.Column(sq.String(length=40), unique=True)

class book (Base):
    __tablename__ = 'book'
    id = sq.Column(sq.Integer, primary_key=True )
    title = sq.Column(sq.String(length=40))
    id_publisher= sq.Column(sq.Integer, sq.ForeignKey("Publisher.id"), nullable=False)

    publisher = relationship(Publisher, backref="book")