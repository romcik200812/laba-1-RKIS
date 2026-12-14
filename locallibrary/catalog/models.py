from django.db import models
from django.urls import reverse


class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.last_name}, {self.first_name}'


class Genre(models.Model):
    name = models.CharField(max_length=200, help_text='Введите жанр книги')

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.RESTRICT, null=True)
    summary = models.TextField(max_length=1000, help_text='Введите краткое описание')
    genre = models.ManyToManyField(Genre, help_text='Выберите жанр')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('book-detail', args=[str(self.id)])


class BookInstance(models.Model):
    STATUS_CHOICES = (
        ('m', 'Обслуживание'),
        ('o', 'В наличии'),
        ('a', 'Выдана'),
        ('r', 'Забронирована'),
    )
    book = models.ForeignKey(Book, on_delete=models.RESTRICT, null=True)
    imprint = models.CharField(max_length=200)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, blank=True, default='m', help_text='Статус книги')

    def __str__(self):
        return f'{self.id} ({self.book.title})'