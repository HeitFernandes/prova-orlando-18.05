from django.urls import path

from core.views import (
    login,
    logout,
    home,
    link_create,
    link_update,
    link_delete,
)


urlpatterns = [
    path('login/', login, name='login'),
    path('logout/', logout, name='logout'),
    path('index/', home, name='index'),
    path('', home, name='home'),

    path('links/novo/', link_create, name='link_create'),
    path('links/<int:pk>/editar/', link_update, name='link_update'),
    path('links/<int:pk>/remover/', link_delete, name='link_delete'),
]