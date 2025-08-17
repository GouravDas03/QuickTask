from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='todos-index'),
    path('update/<int:pk>/', views.update, name='todos-update'),
    path('delete/<int:pk>/', views.delete, name='todos-delete'),
    # path('login/', views.sign_in, name='login'),
    # path('logout/', views.sign_out, name='logout'),
    # path('auth-receiver', views.auth_receiver, name='auth_receiver'),
]