from django.urls import path
from . import views

urlpatterns = [
    path('', views.todo_list, name='home'),
    path('toggle/<int:task_id>/', views.toggle_task, name='toggle'),
    path('delete/<int:task_id>/', views.delete_task, name='delete'),
]
