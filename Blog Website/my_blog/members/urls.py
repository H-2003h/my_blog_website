from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_view, name='main'),
    path('categories/', views.categories_list, name='categories'),


    path('blogs/', views.blogs_list, name='blogs'),
    path('users/', views.users_list, name='users'),
    path('comments/', views.comments_list, name='comments'),
    path('comments/add', views.add_comment, name='add_comment'),
    path('blogdetails/<int:id>', views.blog_details, name='blogdetails'),

]