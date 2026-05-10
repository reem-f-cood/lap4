
from django.urls import path
from apps.bookmodule import views
from . import views



urlpatterns = [
 path('', views.index, name= "books.index"),
 path('list_books/', views.list_books, name= "books.list_books"),
 path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
 path('aboutus/', views.aboutus, name="books.aboutus"),
 path('links/', views.links_page, name='links_page'),
 path('text_formatting', views.text_formatting, name='text_formatting'),
 path('listing', views.listing, name='listing'),
 path('tables', views.tables, name='tables'),
 path('search', views.search_books, name='search_books'),
 path('add/', views.add_book),
path('complex/query', views.complex_query, name="books.complex_query"),
path("lab8/task1/", views.task1, name="lab8_task1"),
path("lab8/task2/", views.task2, name="lab8_task2"),
path("lab8/task3/", views.task3, name="lab8_task3"),
path("lab8/task4/", views.task4, name="lab8_task4"),
path("lab8/task5/", views.task5, name="lab8_task5"),
path("lab8/task7/", views.task7, name="lab8_task7"),
path('lab9/task1/', views.task1, name='lab9_task1'),
path('lab9/task2/', views.task2, name='lab9_task2'),
path('lab9/task3/', views.task3, name='lab9_task3'),
path('lab9/task4/', views.task4, name='lab9_task4'),
path('lab9/task4/', views.task4, name='lab9_task4'),
path('lab9/task5/', views.task5, name='lab9_task5'),
path('lab9/task6/', views.task6, name='lab9_task6'),
path('lab9_part1/listbooks', views.listbooks),
path('lab9_part1/addbook', views.addbook),
path('lab9_part1/editbook/<int:id>', views.editbook),
path('lab9_part1/deletebook/<int:id>', views.deletebook),
path('lab9_part2/listbooks', views.listbooks_form),
path('lab9_part2/addbook', views.addbook_form),
path('lab9_part2/editbook/<int:id>', views.editbook_form),
path('lab9_part2/deletebook/<int:id>', views.deletebook_form),


]
