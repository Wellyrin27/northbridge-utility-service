from rest_framework import authentication
from rest_framework import exceptions
from django.conf import settings


class BearerTokenAuthentication(authentication.BaseAuthentication):
    """
    Кастомная аутентификация через Bearer токен из заголовка Authorization.
    Токен проверяется из переменной окружения API_TOKEN.
    """

    def authenticate(self, request):
        auth_header = request.headers.get('Authorization', '')
        
        if not auth_header.startswith('Bearer '):
            # Для GET запросов аутентификация не требуется
            if request.method == 'GET':
                return None
            # Для остальных методов требуется токен
            raise exceptions.AuthenticationFailed('Authorization header must start with "Bearer "')
        
        token = auth_header.replace('Bearer ', '').strip()
        
        if not token or token != settings.API_TOKEN:
            raise exceptions.AuthenticationFailed('Invalid or missing token')
        
        # Возвращаем None для user, так как у нас нет пользователя
        # Но токен валиден, поэтому возвращаем кортеж (None, token)
        return (None, token)

