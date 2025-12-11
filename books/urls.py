from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_books_iew, name='list-books'),
]