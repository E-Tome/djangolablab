from . import views
from django.urls import path

urlpatterns = [
    path('', views.index, name='index'),
    path('contact/', views.contact, name='contact'),
    path('books/', views.view_all_books, name='allbooks'),
    path('books/<int:book_id>', views.view_book, name='singlebook'),
    path('books/year/<int:year>', views.books_by_year, name='yearbooks'),
    path('books/category/<str:category>', views.books_by_category, name='catbooks'),
    path('books/category/<str:category>/year/<int:year>', views.books_by_year_and_category),
    path('books/year/<int:year>/category/<str:category>', views.books_by_year_and_category),
]