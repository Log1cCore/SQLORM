from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

engine = create_engine('sqlite:///library.db', echo=True)
print(engine)

Base = declarative_base()

class Author(Base):
    __tablename__ = 'authors'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    birth_year = Column(Integer)

class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    year = Column(Integer)
    author_id = Column(Integer, ForeignKey('authors.id'))

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

if session.query(Author).count() == 0:
    # Авторы
    a1 = Author(name="Лев Толстой", birth_year=1828)
    a2 = Author(name="Джордж Оруэлл", birth_year=1903)
    a3 = Author(name="Михаил Булгаков", birth_year=1891)
    session.add_all([a1, a2, a3])
    session.commit()

    books = [
        Book(title="Война и мир", year=1869, author_id=a1.id),
        Book(title="Анна Каренина", year=1877, author_id=a1.id),
        Book(title="1984", year=1949, author_id=a2.id),
        Book(title="Скотный двор", year=1945, author_id=a2.id),
        Book(title="Мастер и Маргарита", year=1967, author_id=a3.id),
    ]
    session.add_all(books)
    session.commit()

print("\n=== Все авторы ===")
authors = session.query(Author.name).all()
for name, in authors:
    print(name)

author_to_update = session.query(Author).filter_by(name="Джордж Оруэлл").first()
if author_to_update:
    author_to_update.name = "Джордж Оруэлл (изменён)"
    session.commit()
    print("\nИмя автора изменено.")

book_to_delete = session.query(Book).filter_by(title="Скотный двор").first()
if book_to_delete:
    session.delete(book_to_delete)
    session.commit()
    print("Книга 'Скотный двор' удалена.")

print("\n=== Книги по убыванию года ===")
books_desc = session.query(Book.title, Book.year).order_by(Book.year.desc()).all()
for title, year in books_desc:
    print(f"{title} ({year})")

print("\n=== Книги после 1950 года ===")
books_after_1950 = session.query(Book.title, Book.year).filter(Book.year > 1950).all()
for title, year in books_after_1950:
    print(f"{title} ({year})")

print("\n=== Поиск автора по имени ===")
found_author = session.query(Author).filter(Author.name.like("%Оруэлл%")).first()
if found_author:
    print(f"Найден: {found_author.name}")
else:
    print("Автор не найден")

total_books = session.query(func.count(Book.id)).scalar()
print(f"\nОбщее количество книг: {total_books}")

print("\n=== Первые 3 книги по алфавиту ===")
first_three = session.query(Book.title).order_by(Book.title).limit(3).all()
for title, in first_three:
    print(title)

session.close()