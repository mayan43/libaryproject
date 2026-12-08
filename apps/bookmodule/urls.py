from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="books.index"),
    path('list_books/', views.list_books, name="books.list_books"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),

    path('index2/<int:val1>/', views.index2, name="books.index2"),

    path('html5/links', views.links, name='books.links'),
    path('html5/text/formatting', views.formatting, name='books.formatting'),
    path('html5/listing', views.listing, name='books.listing'),
    path('html5/tables', views.tables, name='books.tables'),
    path('search', views.searchBooks, name="books.search"),
    path('simple/query', views.simple_query, name='book.simple.query'),
    path('complex/query', views.complex_query, name='book.complex.query'),

    path('lab8/task1/', views.lab8_task1, name='lab8_task1'),
    path('lab8/task2', views.lab8_task2, name='lab8_task2'),
    path('lab8/task3', views.lab8_task3, name='lab8_task3'),
    path('lab8/task4', views.lab8_task4, name='lab8_task4'),
    path('lab8/task5', views.lab8_task5, name='lab8_task5'),
    path('lab8/task7', views.lab8_task7, name='lab8_task7'),

    path('lab9/task1', views.lab9_task1, name='lab9_task1'),
    path('lab9/task2', views.lab9_task2, name='lab9_task2'),
    path('lab9/task3', views.lab9_task3, name='lab9_task3'),
    path('lab9/task4', views.lab9_task4, name='lab9_task4'),
    path('lab9/task5', views.lab9_task5, name='lab9_task5'),
    path('lab9/task6', views.lab9_task6, name='lab9_task6'),

    # Lab 10 - Part 1
    path('lab9_part1/listbooks', views.lab10_p1_listbooks, name='lab10_p1_listbooks'),
    path('lab9_part1/addbook', views.lab10_p1_addbook, name='lab10_p1_addbook'),
    path('lab9_part1/editbook/<int:id>', views.lab10_p1_editbook, name='lab10_p1_editbook'),
    path('lab9_part1/deletebook/<int:id>', views.lab10_p1_deletebook, name='lab10_p1_deletebook'),

    # Lab 10 - Part 2
    path('lab9_part2/listbooks', views.lab10_p2_listbooks, name='lab10_p2_listbooks'),
    path('lab9_part2/addbook', views.lab10_p2_addbook, name='lab10_p2_addbook'),
    path('lab9_part2/editbook/<int:id>', views.lab10_p2_editbook, name='lab10_p2_editbook'),
    path('lab9_part2/deletebook/<int:id>', views.lab10_p2_deletebook, name='lab10_p2_deletebook'),

    # Lab 11 - Task 1
    path('lab11/t1/list', views.lab11_t1_list, name='lab11_t1_list'),
    path('lab11/t1/add', views.lab11_t1_add, name='lab11_t1_add'),
    path('lab11/t1/edit/<int:id>', views.lab11_t1_edit, name='lab11_t1_edit'),
    path('lab11/t1/delete/<int:id>', views.lab11_t1_delete, name='lab11_t1_delete'),

    # Lab 11 - Task 2
    path('lab11/t2/list', views.lab11_t2_list, name='lab11_t2_list'),
    path('lab11/t2/add', views.lab11_t2_add, name='lab11_t2_add'),
    path('lab11/t2/edit/<int:id>', views.lab11_t2_edit, name='lab11_t2_edit'),
    path('lab11/t2/delete/<int:id>', views.lab11_t2_delete, name='lab11_t2_delete'),

    # Lab 11 - Task 3
    path('lab11/t3/covers', views.lab11_t3_covers, name='lab11_t3_covers'),

    # Lab 12 - Users Auth
    path('users/register', views.register_user, name='register_user'),
    path('users/login', views.login_user, name='login_user'),
    path('users/logout', views.logout_user, name='logout_user'),
]