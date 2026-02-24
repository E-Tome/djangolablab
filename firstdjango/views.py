from django.shortcuts import render, get_object_or_404
from .models import *

# Create your views here.
def index(request):
    return render(request, 'index.html')

def contact(request):
    return render(request, 'contact.html')

def view_all_books(request):
    books = Book.objects.all()
    return render(request, 'view_all_books.html', {'books': books})

def view_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'view_book.html', {'book': book})

def books_by_year(request, year):
    books = Book.objects.filter(year=year)
    return render(request, 'view_all_books.html', {'books': books})

def books_by_category(request, category):
    books = Book.objects.filter(category__iexact=category)
    return render(request, 'view_all_books.html', {'books': books})

def books_by_year_and_category(request, year, category):
    books = Book.objects.filter(category__iexact=category, year=year)
    return render(request, 'view_all_books.html', {'books': books})