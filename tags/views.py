from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Tag
from .serializers import TagSerializer
from northbridge_utility_service.permissions import TokenRequiredForWrite


class TagViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с тегами.
    GET - доступен всем
    POST/PUT/DELETE - требуют токен в заголовке Authorization: Bearer <token>
    """
    queryset = Tag.objects.filter(deleted_at__isnull=True)
    serializer_class = TagSerializer
    permission_classes = [TokenRequiredForWrite]
    
    def get_queryset(self):
        """Возвращает только неудаленные теги"""
        return Tag.objects.filter(deleted_at__isnull=True).order_by('name')
    
    def destroy(self, request, *args, **kwargs):
        """Soft delete вместо физического удаления"""
        instance = self.get_object()
        instance.delete()  # Вызывает soft delete
        return Response(status=status.HTTP_200_OK)
