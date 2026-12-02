from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator


class Status(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название')

    def __str__(self):
        return self.name


class Type(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название')

    def __str__(self):
        return self.name


class Todo(models.Model):
    summary = models.CharField(max_length=200, validators=[MaxLengthValidator(20)], verbose_name='Краткое описание')
    description = models.TextField(null=True, validators=[MinLengthValidator(20)], blank=True, verbose_name='Полное описание')
    status = models.ForeignKey('webapp.Status', on_delete=models.PROTECT, related_name='todos', verbose_name='Статус')
    type = models.ManyToManyField('webapp.Type', related_name='todos', verbose_name='Типы')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Время обновления')

    def __str__(self):
        return f"{self.id}. {self.summary}"