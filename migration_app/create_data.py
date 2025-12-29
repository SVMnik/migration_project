import asyncio
import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'migration_project.settings')
django.setup()

from migration_app.models import Author, Book, Genre, BookGenre, AuthorProfile

async def create_test_data():
    # 1. Связь один-к-одному (Author ↔ AuthorProfile)
    author1 = await Author.create_author_async(
        name="Лев Толстой",
        email="tolstoy@example.com",
        birth_date=date(1828, 9, 9),
        country="Россия"
    )
    
    # Создаем профиль (OneToOne) асинхронно
    profile1 = await AuthorProfile.create_profile_async(
        author=author1,
        biography="Великий русский писатель, автор 'Войны и мира'",
        website="https://example.com/tolstoy",
        awards="Нобелевская премия по литературе (номинация)"
    )
    
    author2 = await Author.create_author_async(
        name="Федор Достоевский",
        email="dostoevsky@example.com",
        birth_date=date(1821, 11, 11),
        country="Россия"
    )
    
    profile2 = await AuthorProfile.create_profile_async(
        author=author2,
        biography="Русский писатель, мыслитель, философ",
        awards="Член-корреспондент Петербургской АН"
    )
    
    # 2. Связь один-ко-многим (Author → Book)
    book1 = await Book.create_book_async(
        title="Война и мир",
        author=author1,
        published_date=date(1869, 1, 1),
        pages=1225,
        price=1500.00,
        is_bestseller=True
    )
    
    book2 = await Book.create_book_async(
        title="Анна Каренина",
        author=author1,
        published_date=date(1877, 1, 1),
        pages=864,
        price=1200.00,
        is_bestseller=False  # Явно указываем значение
    )
    
    book3 = await Book.create_book_async(
        title="Преступление и наказание",
        author=author2,
        published_date=date(1866, 1, 1),
        pages=672,
        price=1000.00,
        is_bestseller=True
    )
    
    # 3. Связь многие-ко-многим (Book ↔ Genre)
    novel = await Genre.create_genre_async(
        name="Роман", 
        description="Большое повествовательное произведение"
    )
    classic = await Genre.create_genre_async(
        name="Классика", 
        description="Классическая литература"
    )
    drama = await Genre.create_genre_async(
        name="Драма", 
        description="Драматические произведения"
    )
    philosophy = await Genre.create_genre_async(
        name="Философия", 
        description="Философские произведения"
    )
    
    # Создаем связи многие-ко-многим асинхронно
    await BookGenre.create_bookgenre_async(book=book1, genre=novel)
    await BookGenre.create_bookgenre_async(book=book1, genre=classic)
    await BookGenre.create_bookgenre_async(book=book1, genre=drama)
    
    await BookGenre.create_bookgenre_async(book=book2, genre=novel)
    await BookGenre.create_bookgenre_async(book=book2, genre=drama)
    
    await BookGenre.create_bookgenre_async(book=book3, genre=novel)
    await BookGenre.create_bookgenre_async(book=book3, genre=philosophy)
    await BookGenre.create_bookgenre_async(book=book3, genre=classic)
    
    print("Тестовые данные успешно созданы!")
    
    # Демонстрация работы с данными
    from asgiref.sync import sync_to_async
    
    # Для получения связанных объектов используем sync_to_async
    get_author_books = sync_to_async(lambda: list(author1.books.all()))
    books = await get_author_books()
    
    print(f"\nАвтор: {author1.name}")
    print(f"Книги автора: {[book.title for book in books]}")
    
    get_profile = sync_to_async(lambda: author1.profile)
    profile = await get_profile()
    print(f"Профиль автора: {profile.biography[:50]}...")
    
    from asgiref.sync import sync_to_async

    get_book_genres = sync_to_async(lambda: list(book3.bookgenre_set.select_related('genre').all()))
    book_genres = await get_book_genres()

    get_genre_names = sync_to_async(lambda: [bg.genre.name for bg in book_genres])
    genre_names = await get_genre_names()

    print(f"\nКнига: {book3.title}")
    print(f"Жанры книги: {genre_names}")

if __name__ == "__main__":
    asyncio.run(create_test_data())