import sqlalchemy
from sqlalchemy.orm import sessionmaker
from model import create_tables, publisher,book,stock,shop,sale

DSN = 'postgresql://postgres:postgres@localhost:5432/'
engine = sqlalchemy.create_engine(DSN)

create_tables(engine)

Session = sessionmaker(bind=engine)
session = Session()



