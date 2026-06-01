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

# publisher_query = input ('Введите фамилию автора: ')
q = session.query(Publisher).join(Book).all()
print(type(q))
for p in q:
    print (p.id, p.name)
    for b in p.book:
        print("\t", b.id, b.title)




