from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Book
from categories.models import Category


def book_list(request):
    """Корневая страница со списком книг"""
    category_id = request.GET.get('category')
    cursor = request.GET.get('cursor')
    
    # Получаем книги, отсортированные по дате создания (свежие в начале)
    books = Book.objects.filter(deleted_at__isnull=True).select_related('category').prefetch_related('tags').order_by('-created_at')
    
    # Фильтрация по категории
    if category_id:
        try:
            category = Category.objects.get(id=category_id, deleted_at__isnull=True)
            books = books.filter(category=category)
        except Category.DoesNotExist:
            category = None
    else:
        category = None
    
    # Получаем все категории для фильтра
    categories = Category.objects.filter(deleted_at__isnull=True).order_by('name')
    
    # Cursor-based pagination
    if cursor:
        try:
            cursor_id = int(cursor)
            books = books.filter(id__lt=cursor_id)
        except (ValueError, TypeError):
            cursor_id = None
    else:
        cursor_id = None
    
    # Берем первые 50 книг
    books_list = list(books[:51])  # Берем 51, чтобы проверить, есть ли еще
    
    has_more = len(books_list) > 50
    if has_more:
        books_list = books_list[:50]
        next_cursor = books_list[-1].id if books_list else None
    else:
        next_cursor = None
    
    # Если это AJAX запрос, возвращаем JSON
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        books_data = []
        for book in books_list:
            tags = list(book.tags.all())
            books_data.append({
                'id': book.id,
                'name': book.name,
                'category': book.category.name,
                'category_id': book.category.id,
                'tags': [{'id': tag.id, 'name': tag.name} for tag in tags],
                'created_at': book.created_at.isoformat(),
            })
        
        return JsonResponse({
            'books': books_data,
            'has_more': has_more,
            'next_cursor': next_cursor,
        }, safe=False)
    
    # Обычный запрос - возвращаем HTML
    context = {
        'books': books_list,
        'categories': categories,
        'selected_category': category,
        'has_more': has_more,
        'next_cursor': next_cursor,
    }
    
    return render(request, 'books/list.html', context)


def book_detail(request, book_id):
    """Детальная страница книги"""
    book = get_object_or_404(
        Book.objects.select_related('category').prefetch_related('tags'),
        id=book_id,
        deleted_at__isnull=True
    )
    
    context = {
        'book': book,
    }
    
    return render(request, 'books/detail.html', context)

