from django.urls import path
from . import views

urlpatterns = [
    path('', views.catalog, name='movie_catalog'),
    path('create/', views.create, name='create_movie'),
    path('update/<int:pk>', views.update, name='update_movie'),
    path('delete/<int:pk>', views.delete, name='delete_movie')
]
