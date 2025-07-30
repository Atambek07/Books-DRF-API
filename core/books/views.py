from django.shortcuts import render
from rest_framework import generics
from . import serializers, models

class BookListAPI(generics.ListAPIView):
    queryset = models.Book.objects.all()
    serializer_class = serializers.BookSerializer

class BookDetailAPI(generics.RetrieveAPIView):
    queryset = models.Book.objects.all()
    serializer_class = serializers.BookSerializer

class BookCreateAPI(generics.CreateAPIView):
    queryset = models.Book.objects.all()
    serializer_class = serializers.BookSerializer

class BookUpdateAPI(generics.UpdateAPIView):
    queryset = models.Book.objects.all()
    serializer_class = serializers.BookSerializer

class BookDeleteAPI(generics.DestroyAPIView):
    queryset = models.Book.objects.all()
    serializer_class = serializers.BookSerializer




class UserBookListAPI(generics.ListAPIView):
    queryset = models.UserBook.objects.all()
    serializer_class = serializers.UserBookSerializer

class UserBookDetailAPI(generics.RetrieveAPIView):
    queryset = models.UserBook.objects.all()
    serializer_class = serializers.UserBookSerializer

class UserBookCreateAPI(generics.CreateAPIView):
    queryset = models.UserBook.objects.all()
    serializer_class = serializers.UserBookSerializer

class UserBookUpdateAPI(generics.UpdateAPIView):
    queryset = models.UserBook.objects.all()
    serializer_class = serializers.UserBookSerializer

class UserBookDeleteAPI(generics.DestroyAPIView):
    queryset = models.UserBook.objects.all()
    serializer_class = serializers.UserBookSerializer


class ReadingGoalsListAPI(generics.ListAPIView):
    queryset = models.ReadingGoals.objects.all()
    serializer_class = serializers.ReadingGoalsSerializer

class ReadingGoalsDetailAPI(generics.RetrieveAPIView):
    queryset = models.ReadingGoals.objects.all()
    serializer_class = serializers.ReadingGoalsSerializer

class ReadingGoalsCreateAPI(generics.CreateAPIView):
    queryset = models.ReadingGoals.objects.all()
    serializer_class = serializers.ReadingGoalsSerializer

class ReadingGoalsUpdateAPI(generics.UpdateAPIView):
    queryset = models.ReadingGoals.objects.all()
    serializer_class = serializers.ReadingGoalsSerializer

class ReadingGoalsDeleteAPI(generics.DestroyAPIView):
    queryset = models.ReadingGoals.objects.all()
    serializer_class = serializers.ReadingGoalsSerializer
