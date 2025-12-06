from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Category
from .serializers import CategorySerializer
from northbridge_utility_service.permissions import TokenRequiredForWrite


class CategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с категориями.
    GET - доступен всем
    POST/PUT/DELETE - требуют токен в заголовке Authorization: Bearer <token>
    """
    queryset = Category.objects.filter(deleted_at__isnull=True)
    serializer_class = CategorySerializer
    permission_classes = [TokenRequiredForWrite]
    
    def get_queryset(self):
        """Возвращает только неудаленные категории"""
        return Category.objects.filter(deleted_at__isnull=True).order_by('name')
    
    def destroy(self, request, *args, **kwargs):
        """Soft delete вместо физического удаления"""
        instance = self.get_object()
        instance.delete()  # Вызывает soft delete
        return Response(status=status.HTTP_200_OK)
