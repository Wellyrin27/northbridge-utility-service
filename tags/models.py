from django.db import models
from django.utils import timezone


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


class Tag(TimeStampedModel):
    """Модель тега"""
    name = models.CharField(max_length=255, unique=True, verbose_name='Название')

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'
        ordering = ['name']

    def __str__(self):
        return self.name
