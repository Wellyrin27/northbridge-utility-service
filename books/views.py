from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer
from northbridge_utility_service.permissions import TokenRequiredForWrite


class BookViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с книгами.
    GET - доступен всем
    POST/PUT/DELETE - требуют токен в заголовке Authorization: Bearer <token>
    """
    queryset = Book.objects.filter(deleted_at__isnull=True)
    serializer_class = BookSerializer
    permission_classes = [TokenRequiredForWrite]
    
    def get_queryset(self):
        """Возвращает только неудаленные книги с оптимизацией запросов"""
        return Book.objects.filter(
            deleted_at__isnull=True
        ).select_related('category').prefetch_related('tags').order_by('name')
    
    def destroy(self, request, *args, **kwargs):
        """Soft delete вместо физического удаления"""
        instance = self.get_object()
        instance.delete()  # Вызывает soft delete
        return Response(status=status.HTTP_200_OK)
