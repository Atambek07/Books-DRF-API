from django.urls import path
from . import views

urlpatterns = [
    path('books-list/', views.BookListAPI.as_view(), name='book-list'),
    path('books-detail-list/<int:pk>/', views.BookDetailAPI.as_view(), name='book-detail'),
    path('books-create/', views.BookCreateAPI.as_view(), name='book-create'),
    path('books-update/<int:pk>/', views.BookUpdateAPI.as_view(), name='book-update'),
    path('books-delete/<int:pk>/', views.BookDeleteAPI.as_view(), name='book-delete'),

    path('user_books-list/', views.UserBookListAPI.as_view(), name='user-book-list'),
    path('user_books-detail-list/<int:pk>/', views.UserBookDetailAPI.as_view(), name='user-book-list'),
    path('user_books-create/', views.UserBookCreateAPI.as_view(), name='user-book-create'),
    path('userbooks-update/<int:pk>/', views.UserBookUpdateAPI.as_view(), name='user-book-update'),
    path('userbooks-delete/<int:pk>/', views.UserBookDeleteAPI.as_view(), name='user-book-delete'),

    path('reading-goals-list/', views.ReadingGoalsListAPI.as_view(), name='reading-goal-list'),
    path('reading-goals-detail-list/<int:pk>/', views.ReadingGoalsDetailAPI.as_view(), name='reading-goal-detail'),
    path('reading-goals-create/', views.ReadingGoalsCreateAPI.as_view(), name='reading-goal-create'),
    path('reading-goals-update/<int:pk>/', views.ReadingGoalsUpdateAPI.as_view(), name='reading-goal-update'),
    path('reading-goals-delete/<int:pk>/', views.ReadingGoalsDeleteAPI.as_view(), name='reading-goal-delete'),
]