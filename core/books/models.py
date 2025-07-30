from django.contrib.auth.models import User
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    publicationDate = models.DateField()
    language = models.CharField(max_length=100)
    pages = models.IntegerField()

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'book'
        verbose_name_plural = 'books'
        ordering = ['-id']

class UserBook(models.Model):
    STATUS_CHOICES = [
        ('read', 'Прочитано'),
        ('reading', 'Читаю'),
        ('want_to_read', 'Хочу прочитать'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    status = models.CharField(max_length=100, choices=STATUS_CHOICES, default='want_to_read')
    rating = models.FloatField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.book.title

    class Meta:
        verbose_name = 'userbook'
        verbose_name_plural = 'userbooks'
        ordering = ['-id']
        unique_together = ('user', 'book')

class ReadingGoals(models.Model):
    year = models.IntegerField()
    target_book_count = models.IntegerField()
    is_complete = models.BooleanField(default=False)

    def __str__(self):
        return str(self.year)


    class Meta:
        verbose_name = 'reading-goals'
        ordering = ['-year']