from django.contrib import admin
from .models import Author, Book, Genre, BookGenre, AuthorProfile

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'country', 'birth_date')
    search_fields = ('name', 'email')

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date', 'price', 'is_bestseller')
    list_filter = ('is_bestseller', 'published_date')
    search_fields = ('title', 'author__name')

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'popularity_score')
    search_fields = ('name',)

admin.site.register(BookGenre)
admin.site.register(AuthorProfile)