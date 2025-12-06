import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from .models import Category


def check_token(request):
    """Проверка токена из заголовка Authorization"""
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return False
    token = auth_header.replace('Bearer ', '')
    return token == settings.API_TOKEN


@csrf_exempt
@require_http_methods(["GET", "POST"])
def category_list(request):
    """Список всех категорий (GET) или создание новой категории (POST)"""
    if request.method == 'GET':
        categories = Category.objects.filter(deleted_at__isnull=True)
        data = [{
            'id': category.id,
            'name': category.name,
            'created_at': category.created_at.isoformat(),
            'updated_at': category.updated_at.isoformat(),
            'deleted_at': category.deleted_at.isoformat() if category.deleted_at else None,
        } for category in categories]
        return JsonResponse(data, safe=False)
    
    elif request.method == 'POST':
        if not check_token(request):
            return JsonResponse({'error': 'Unauthorized. Invalid or missing token.'}, status=401)
        
        try:
            body = json.loads(request.body)
            name = body.get('name')
            if not name:
                return JsonResponse({'error': 'Name is required'}, status=400)
            
            try:
                category = Category.objects.create(name=name)
            except Exception as e:
                return JsonResponse({'error': f'Failed to create category: {str(e)}'}, status=400)
            
            return JsonResponse({
                'id': category.id,
                'name': category.name,
                'created_at': category.created_at.isoformat(),
                'updated_at': category.updated_at.isoformat(),
                'deleted_at': category.deleted_at.isoformat() if category.deleted_at else None,
            }, status=201)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["GET", "PUT", "DELETE"])
def category_detail(request, category_id):
    """Получение (GET), обновление (PUT) или удаление (DELETE) категории"""
    try:
        category = Category.objects.get(id=category_id, deleted_at__isnull=True)
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)
    
    if request.method == 'GET':
        return JsonResponse({
            'id': category.id,
            'name': category.name,
            'created_at': category.created_at.isoformat(),
            'updated_at': category.updated_at.isoformat(),
            'deleted_at': category.deleted_at.isoformat() if category.deleted_at else None,
        })
    
    elif request.method == 'PUT':
        if not check_token(request):
            return JsonResponse({'error': 'Unauthorized. Invalid or missing token.'}, status=401)
        
        try:
            body = json.loads(request.body)
            name = body.get('name')
            if name:
                category.name = name
                category.save()
            
            return JsonResponse({
                'id': category.id,
                'name': category.name,
                'created_at': category.created_at.isoformat(),
                'updated_at': category.updated_at.isoformat(),
                'deleted_at': category.deleted_at.isoformat() if category.deleted_at else None,
            })
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    elif request.method == 'DELETE':
        if not check_token(request):
            return JsonResponse({'error': 'Unauthorized. Invalid or missing token.'}, status=401)
        
        category.delete()  # Soft delete
        return JsonResponse({'message': 'Category deleted successfully'}, status=200)
