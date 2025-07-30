from rest_framework import serializers
from .models import Book, UserBook, ReadingGoals


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class UserBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserBook
        fields = '__all__'

class BookDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class ReadingGoalsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReadingGoals
        fields = '__all__'