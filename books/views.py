import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from .models import Book
from categories.models import Category
from tags.models import Tag


def check_token(request):
    """Проверка токена из заголовка Authorization"""
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return False
    token = auth_header.replace('Bearer ', '')
    return token == settings.API_TOKEN


@csrf_exempt
@require_http_methods(["GET", "POST"])
def book_list(request):
    """Список всех книг (GET) или создание новой книги (POST)"""
    if request.method == 'GET':
        books = Book.objects.filter(deleted_at__isnull=True).select_related('category').prefetch_related('tags')
        data = [{
            'id': book.id,
            'name': book.name,
            'description': book.description,
            'category_id': book.category.id,
            'category_name': book.category.name,
            'tags': [{'id': tag.id, 'name': tag.name} for tag in book.tags.all()],
            'created_at': book.created_at.isoformat(),
            'updated_at': book.updated_at.isoformat(),
            'deleted_at': book.deleted_at.isoformat() if book.deleted_at else None,
        } for book in books]
        return JsonResponse(data, safe=False)
    
    elif request.method == 'POST':
        if not check_token(request):
            return JsonResponse({'error': 'Unauthorized. Invalid or missing token.'}, status=401)
        
        try:
            body = json.loads(request.body)
            name = body.get('name')
            description = body.get('description', '')
            category_id = body.get('category_id')
            tag_ids = body.get('tags', [])
            
            if not name:
                return JsonResponse({'error': 'Name is required'}, status=400)
            if not category_id:
                return JsonResponse({'error': 'category_id is required'}, status=400)
            
            try:
                category = Category.objects.get(id=category_id, deleted_at__isnull=True)
            except Category.DoesNotExist:
                return JsonResponse({'error': 'Category not found'}, status=404)
            
            book = Book.objects.create(name=name, description=description, category=category)
            
            if tag_ids:
                tags = Tag.objects.filter(id__in=tag_ids, deleted_at__isnull=True)
                book.tags.set(tags)
            
            return JsonResponse({
                'id': book.id,
                'name': book.name,
                'description': book.description,
                'category_id': book.category.id,
                'category_name': book.category.name,
                'tags': [{'id': tag.id, 'name': tag.name} for tag in book.tags.all()],
                'created_at': book.created_at.isoformat(),
                'updated_at': book.updated_at.isoformat(),
                'deleted_at': book.deleted_at.isoformat() if book.deleted_at else None,
            }, status=201)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["GET", "PUT", "DELETE"])
def book_detail(request, book_id):
    """Получение (GET), обновление (PUT) или удаление (DELETE) книги"""
    try:
        book = Book.objects.select_related('category').prefetch_related('tags').get(
            id=book_id, deleted_at__isnull=True
        )
    except Book.DoesNotExist:
        return JsonResponse({'error': 'Book not found'}, status=404)
    
    if request.method == 'GET':
        return JsonResponse({
            'id': book.id,
            'name': book.name,
            'description': book.description,
            'category_id': book.category.id,
            'category_name': book.category.name,
            'tags': [{'id': tag.id, 'name': tag.name} for tag in book.tags.all()],
            'created_at': book.created_at.isoformat(),
            'updated_at': book.updated_at.isoformat(),
            'deleted_at': book.deleted_at.isoformat() if book.deleted_at else None,
        })
    
    elif request.method == 'PUT':
        if not check_token(request):
            return JsonResponse({'error': 'Unauthorized. Invalid or missing token.'}, status=401)
        
        try:
            body = json.loads(request.body)
            
            if 'name' in body:
                book.name = body['name']
            if 'description' in body:
                book.description = body['description']
            if 'category_id' in body:
                try:
                    category = Category.objects.get(id=body['category_id'], deleted_at__isnull=True)
                    book.category = category
                except Category.DoesNotExist:
                    return JsonResponse({'error': 'Category not found'}, status=404)
            if 'tags' in body:
                tag_ids = body['tags']
                tags = Tag.objects.filter(id__in=tag_ids, deleted_at__isnull=True)
                book.tags.set(tags)
            
            book.save()
            
            return JsonResponse({
                'id': book.id,
                'name': book.name,
                'description': book.description,
                'category_id': book.category.id,
                'category_name': book.category.name,
                'tags': [{'id': tag.id, 'name': tag.name} for tag in book.tags.all()],
                'created_at': book.created_at.isoformat(),
                'updated_at': book.updated_at.isoformat(),
                'deleted_at': book.deleted_at.isoformat() if book.deleted_at else None,
            })
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    elif request.method == 'DELETE':
        if not check_token(request):
            return JsonResponse({'error': 'Unauthorized. Invalid or missing token.'}, status=401)
        
        book.delete()  # Soft delete
        return JsonResponse({'message': 'Book deleted successfully'}, status=200)
