from django.urls import include, path
from rest_framework import routers
from Vet_app import views
from rest_framework.routers import DefaultRouter

enrutador = routers.DefaultRouter()
enrutador.register(r'usuarios', views.UsuarioViewSet)
enrutador.register(r'mascotas', views.MascotaViewSet)

from .views import (
    landing_page,
    UsuarioListView,
    UsuarioDetailView,
    UsuarioCreateView,
    UsuarioUpdateView,
    UsuarioDeleteView,
    MascotaListView,
    MascotaDetailView,
    MascotaCreateView,
    MascotaUpdateView,
    MascotaDeleteView,
)



urlpatterns = [
    path('', views.landing_page, name='landing_page'),
    path('api/', include(enrutador.urls)),

        # Rutas Usuarios
    path('usuarios/', UsuarioListView.as_view(), name='usuario_list'),
    path('usuarios/nuevo/', UsuarioCreateView.as_view(), name='usuario_create'),
    path('usuarios/<int:pk>/', UsuarioDetailView.as_view(), name='usuario_detail'),
    path('usuarios/<int:pk>/editar/', UsuarioUpdateView.as_view(), name='usuario_update'),
    path('usuarios/<int:pk>/eliminar/', UsuarioDeleteView.as_view(), name='usuario_delete'),

    # Rutas Mascotas
    path('mascotas/', MascotaListView.as_view(), name='mascota_list'),
    path('mascotas/nueva/', MascotaCreateView.as_view(), name='mascota_create'),
    path('mascotas/<int:pk>/', MascotaDetailView.as_view(), name='mascota_detail'),
    path('mascotas/<int:pk>/editar/', MascotaUpdateView.as_view(), name='mascota_update'),
    path('mascotas/<int:pk>/eliminar/', MascotaDeleteView.as_view(), name='mascota_delete'),
]

router = DefaultRouter()
router.register(r'api/usuarios', views.UsuarioViewSet)
router.register(r'api/mascotas', views.MascotaViewSet)

urlpatterns = [
    path('', include(router.urls)),

    # CBV Usuarios
    path('usuarios/', views.UsuarioListView.as_view(), name='usuario_list'),
    path('usuarios/<int:pk>/', views.UsuarioDetailView.as_view(), name='usuario_detail'),
    path('usuarios/crear/', views.UsuarioCreateView.as_view(), name='usuario_create'),
    path('usuarios/<int:pk>/editar/', views.UsuarioUpdateView.as_view(), name='usuario_update'),
    path('usuarios/<int:pk>/eliminar/', views.UsuarioDeleteView.as_view(), name='usuario_delete'),

    # CBV Mascotas
    path('mascotas/', views.MascotaListView.as_view(), name='mascota_list'),
    path('mascotas/<int:pk>/', views.MascotaDetailView.as_view(), name='mascota_detail'),
    path('mascotas/crear/', views.MascotaCreateView.as_view(), name='mascota_create'),
    path('mascotas/<int:pk>/editar/', views.MascotaUpdateView.as_view(), name='mascota_update'),
    path('mascotas/<int:pk>/eliminar/', views.MascotaDeleteView.as_view(), name='mascota_delete'),
]



