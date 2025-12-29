from django.shortcuts import render
from django.http import JsonResponse
from .models import Author, Book, Genre
import asyncio
from asgiref.sync import sync_to_async

async def index(request):
    """Асинхронное представление главной страницы"""
    # Асинхронное получение данных
    authors_count = await sync_to_async(Author.objects.count)()
    books_count = await sync_to_async(Book.objects.count)()
    genres_count = await sync_to_async(Genre.objects.count)()
    
    context = {
        'authors_count': authors_count,
        'books_count': books_count,
        'genres_count': genres_count,
    }
    return render(request, 'migration_app/index.html', context)

async def authors_list(request):
    """Асинхронное представление списка авторов"""
    authors = await sync_to_async(list)(Author.objects.all().select_related('profile'))
    
    data = []
    for author in authors:
        books = await sync_to_async(list)(author.books.all())
        data.append({
            'name': author.name,
            'email': author.email,
            'country': author.country,
            'books_count': len(books),
            'books': [book.title for book in books[:3]],  # Первые 3 книги
        })
    
    return JsonResponse({'authors': data})

async def create_author_async_view(request):
    """Асинхронное создание автора через API"""
    if request.method == 'POST':
        # Здесь будет логика обработки POST-запроса
        return JsonResponse({'status': 'success'})
    return JsonResponse({'error': 'Only POST method allowed'}, status=405)