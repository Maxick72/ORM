import sqlalchemy
import json
from sqlalchemy.orm import sessionmaker
from model import create_tables, Publisher,Book,Stock,Shop,Sale

DSN = 'postgresql://postgres:postgres@localhost:5432/ORM'
engine = sqlalchemy.create_engine(DSN)

create_tables(engine)

Session = sessionmaker(bind=engine)
session = Session()

with open('fixtures/tests_data.json','r') as fd:
    data = json.load(fd)

for record in data:
    model = {
            'publisher' : Publisher,
            'book' : Book,
            'stock' : Stock,
            'shop' :Shop,
            'sale' : Sale
             }[record.get('model')]
    session.add(model(id = record.get('pk'), **record.get('fields')))
session.commit()

publisher_query = input ('Введите наименование издательства: ')

q = session.query(
    Book.title,
    Shop.name,
    Sale.price,
    Sale.date_sale
).select_from(Shop).\
    join(Stock).\
    join(Book).\
    join(Publisher).\
    join(Sale).\
    filter(Publisher.name == publisher_query).all()
for title, shop_name, price, date in q:
    print(f"{title: <20} | {shop_name: <10} | {price: <5} | {date.strftime('%d-%m-%Y')}")



