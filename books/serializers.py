from rest_framework import serializers
from .models import Book
from categories.serializers import CategorySerializer
from tags.serializers import TagSerializer


class BookSerializer(serializers.ModelSerializer):
    """Serializer для модели Book"""
    category = CategorySerializer(read_only=True)
    category_id = serializers.IntegerField(write_only=True, required=True)
    tags = TagSerializer(many=True, read_only=True)
    tag_ids = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        required=False,
        allow_empty=True
    )
    
    class Meta:
        model = Book
        fields = [
            'id', 'name', 'description', 'category', 'category_id',
            'tags', 'tag_ids', 'created_at', 'updated_at', 'deleted_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'deleted_at']
    
    def create(self, validated_data):
        """Создание книги с обработкой категории и тегов"""
        tag_ids = validated_data.pop('tag_ids', [])
        category_id = validated_data.pop('category_id')
        
        from categories.models import Category
        from tags.models import Tag
        
        try:
            category = Category.objects.get(id=category_id, deleted_at__isnull=True)
        except Category.DoesNotExist:
            raise serializers.ValidationError({'category_id': 'Category not found'})
        
        book = Book.objects.create(category=category, **validated_data)
        
        if tag_ids:
            tags = Tag.objects.filter(id__in=tag_ids, deleted_at__isnull=True)
            book.tags.set(tags)
        
        return book
    
    def update(self, instance, validated_data):
        """Обновление книги с обработкой категории и тегов"""
        tag_ids = validated_data.pop('tag_ids', None)
        category_id = validated_data.pop('category_id', None)
        
        if category_id is not None:
            from categories.models import Category
            try:
                category = Category.objects.get(id=category_id, deleted_at__isnull=True)
                instance.category = category
            except Category.DoesNotExist:
                raise serializers.ValidationError({'category_id': 'Category not found'})
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        instance.save()
        
        if tag_ids is not None:
            from tags.models import Tag
            tags = Tag.objects.filter(id__in=tag_ids, deleted_at__isnull=True)
            instance.tags.set(tags)
        
        return instance

