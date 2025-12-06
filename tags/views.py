import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from .models import Tag


def check_token(request):
    """Проверка токена из заголовка Authorization"""
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return False
    token = auth_header.replace('Bearer ', '')
    return token == settings.API_TOKEN


@csrf_exempt
@require_http_methods(["GET", "POST"])
def tag_list(request):
    """Список всех тегов (GET) или создание нового тега (POST)"""
    if request.method == 'GET':
        tags = Tag.objects.filter(deleted_at__isnull=True)
        data = [{
            'id': tag.id,
            'name': tag.name,
            'created_at': tag.created_at.isoformat(),
            'updated_at': tag.updated_at.isoformat(),
            'deleted_at': tag.deleted_at.isoformat() if tag.deleted_at else None,
        } for tag in tags]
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
                tag = Tag.objects.create(name=name)
            except Exception as e:
                return JsonResponse({'error': f'Failed to create tag: {str(e)}'}, status=400)
            
            return JsonResponse({
                'id': tag.id,
                'name': tag.name,
                'created_at': tag.created_at.isoformat(),
                'updated_at': tag.updated_at.isoformat(),
                'deleted_at': tag.deleted_at.isoformat() if tag.deleted_at else None,
            }, status=201)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["GET", "PUT", "DELETE"])
def tag_detail(request, tag_id):
    """Получение (GET), обновление (PUT) или удаление (DELETE) тега"""
    try:
        tag = Tag.objects.get(id=tag_id, deleted_at__isnull=True)
    except Tag.DoesNotExist:
        return JsonResponse({'error': 'Tag not found'}, status=404)
    
    if request.method == 'GET':
        return JsonResponse({
            'id': tag.id,
            'name': tag.name,
            'created_at': tag.created_at.isoformat(),
            'updated_at': tag.updated_at.isoformat(),
            'deleted_at': tag.deleted_at.isoformat() if tag.deleted_at else None,
        })
    
    elif request.method == 'PUT':
        if not check_token(request):
            return JsonResponse({'error': 'Unauthorized. Invalid or missing token.'}, status=401)
        
        try:
            body = json.loads(request.body)
            name = body.get('name')
            if name:
                tag.name = name
                tag.save()
            
            return JsonResponse({
                'id': tag.id,
                'name': tag.name,
                'created_at': tag.created_at.isoformat(),
                'updated_at': tag.updated_at.isoformat(),
                'deleted_at': tag.deleted_at.isoformat() if tag.deleted_at else None,
            })
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    elif request.method == 'DELETE':
        if not check_token(request):
            return JsonResponse({'error': 'Unauthorized. Invalid or missing token.'}, status=401)
        
        tag.delete()  # Soft delete
        return JsonResponse({'message': 'Tag deleted successfully'}, status=200)
