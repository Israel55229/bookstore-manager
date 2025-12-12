from django.shortcuts import render, redirect
from .models import Book, Author

# Create your views here.
# Starting the (( CRUD OPERATION )) with the == READ == Operation first on the Books
def list_books_view(request):
    template_name = 'books/index.html'
    books = Book.objects.all()

    authors = Author.objects.all()
    context = { 'books': books, 'authors': authors }
    return  render(request, template_name, context)





