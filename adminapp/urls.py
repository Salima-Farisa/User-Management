from .views import admin_page, edit, delete_page, block, add_user
from django.urls import path

urlpatterns = [
    path('', admin_page, name="admin"),
    path('edit/<int:id>/', edit, name="edit"),
    path('delete/<int:id>/', delete_page, name="delete"),
    path('block/<int:id>/', block, name="block"),
    path('adduser/', add_user, name="adduser"),
]
