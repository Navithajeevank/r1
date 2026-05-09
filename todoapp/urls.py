from django.urls import path
from . import views

urlpatterns = [
     path('home/',views.home,name='home'),
     path('',views.register,name='register'),
     path('login/',views.loginview,name='login'),
     path('logout/',views.logoutuser,name='logout'),
     
     path('tasks/', views.task_list, name='task_list'),
     path('tasks/create/', views.task_create, name='task_create'),
     path('tasks/<int:pk>/update/', views.task_update, name='task_update'),
     path('tasks/<int:pk>/delete/', views.task_delete, name='task_delete'),
]
