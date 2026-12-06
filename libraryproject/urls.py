

from django.contrib import admin
from django.urls import path
from resources import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.resource_list, name='resource_list'),
    path('add/', views.add_resource, name='add_resource'),
    path('update/<int:resource_id>/', views.update_resource, name='update_resource'),
    path('delete/<int:resource_id>/', views.delete_resource, name='delete_resource'),
]
