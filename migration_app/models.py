from django.db import models
from django.core.exceptions import ValidationError
import asyncio
from asgiref.sync import sync_to_async

#Модель для связи один-к-одному
class Author(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя автора")
    email = models.EmailField(unique=True, verbose_name="Email")
    birth_date = models.DateField(verbose_name="Дата рождения")
    
    country = models.CharField(max_length=50, default='Россия', verbose_name="Страна")

    def clean(self):
        if self.birth_date.year < 1600:
            raise ValidationError({'birth_date': 'Год рождения должен быть не ранее 1900'})
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name
    
    @classmethod
    async def create_author_async(cls, name, email, birth_date, country):
        #Асинхронное создание автора
        author = cls(name=name, email=email, birth_date=birth_date, country=country)
        await sync_to_async(author.save)()
        return author

#Модель для связи один-ко-многим
class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название книги")
    author = models.ForeignKey(Author, on_delete=models.CASCADE, 
                               related_name='books', verbose_name="Автор")
    published_date = models.DateField(verbose_name="Дата публикации")
    pages = models.PositiveIntegerField(verbose_name="Количество страниц")
    price = models.DecimalField(max_digits=10, decimal_places=2, 
                                verbose_name="Цена")
    
    is_bestseller = models.BooleanField(default=False, verbose_name="Бестселлер")

    def clean(self):
        if self.pages < 1:
            raise ValidationError({'pages': 'Книга должна иметь хотя бы 1 страницу'})
        if self.price <= 0:
            raise ValidationError({'price': 'Цена должна быть положительной'})
        if self.published_date.year < 1600:
            raise ValidationError({'published_date': 'Год публикации должен быть не ранее 1900'})
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.title} ({self.author.name})"
    
    @classmethod
    async def create_book_async(cls, title, author, published_date, pages, price, is_bestseller):
        #Асинхронное создание книги
        book = cls(title=title, author=author, published_date=published_date, 
               pages=pages, price=price, is_bestseller=is_bestseller)
        await sync_to_async(book.save)()
        return book

#Модель для связи многие-ко-многим
class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название жанра")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    popularity_score = models.IntegerField(default=0, verbose_name="Популярность")

    def __str__(self):
        return self.name

    @classmethod
    async def create_genre_async(cls, name, description=""):
        genre = cls(name=name, description=description)
        await sync_to_async(genre.save)()
        return genre

#Промежуточная модель для связи многие-ко-многим с дополнительными полями
class BookGenre(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книга")
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, verbose_name="Жанр")
    added_date = models.DateField(auto_now_add=True, verbose_name="Дата добавления")
    
    class Meta:
        unique_together = ('book', 'genre')
    
    def __str__(self):
        return f"{self.book.title} - {self.genre.name}"

    @classmethod
    async def create_bookgenre_async(cls, book, genre):
        bookgenre = cls(book=book, genre=genre)
        await sync_to_async(bookgenre.save)()
        return bookgenre

#Модель для связи один-к-одному
class AuthorProfile(models.Model):
    author = models.OneToOneField(Author, on_delete=models.CASCADE, 
                                  related_name='profile', verbose_name="Автор")
    biography = models.TextField(verbose_name="Биография")
    website = models.URLField(blank=True, verbose_name="Веб-сайт")
    awards = models.TextField(blank=True, verbose_name="Награды")
    
    def __str__(self):
        return f"Профиль {self.author.name}"

    @classmethod
    async def create_profile_async(cls, author, biography, website="", awards=""):
        profile = cls(author=author, biography=biography, website=website, awards=awards)
        await sync_to_async(profile.save)()
        return profile