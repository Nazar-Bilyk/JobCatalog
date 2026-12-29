from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),

    path('vacancies/', views.vacancy_list, name='vacancy_list'),

    path('vacancy/<int:pk>/', views.vacancy_detail, name='vacancy_detail'),

    path('vacancy/add/', views.vacancy_create, name='vacancy_create'),

    path('vacancy/<int:pk>/edit/', views.vacancy_update, name='vacancy_update'),

    path('vacancy/<int:pk>/delete/', views.vacancy_delete, name='vacancy_delete'),
]