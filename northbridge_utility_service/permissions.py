from rest_framework import permissions


class TokenRequiredForWrite(permissions.BasePermission):
    """
    Разрешение: GET запросы доступны всем, 
    POST/PUT/DELETE требуют токен-аутентификации
    """
    
    def has_permission(self, request, view):
        # GET запросы доступны всем
        if request.method == 'GET':
            return True
        
        # Для остальных методов требуется аутентификация
        return request.auth is not None

