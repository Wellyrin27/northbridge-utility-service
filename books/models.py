from django.db import models
from django.utils import timezone
from categories.models import Category
from tags.models import Tag


class TimeStampedModel(models.Model):
    """Базовая модель с полями даты создания, обновления и удаления (soft delete)"""
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    deleted_at = models.DateTimeField(null=True, blank=True, verbose_name='Дата удаления')

    class Meta:
        abstract = True

    def delete(self, using=None, keep_parents=False):
        """Soft delete - устанавливает deleted_at вместо физического удаления"""
        self.deleted_at = timezone.now()
        self.save()

    def hard_delete(self):
        """Физическое удаление записи"""
        super().delete()

    @property
    def is_deleted(self):
        """Проверка, удалена ли запись"""
        return self.deleted_at is not None


class Book(TimeStampedModel):
    """Модель книги"""
    name = models.CharField(max_length=255, verbose_name='Название')
    description = models.TextField(blank=True, null=True, verbose_name='Описание')
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='books',
        verbose_name='Категория'
    )
    tags = models.ManyToManyField(
        Tag,
        related_name='books',
        blank=True,
        verbose_name='Теги'
    )

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['name']

    def __str__(self):
        return self.name
