from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)
from rest_framework import viewsets

from .forms import MascotaForm, UsuarioForm
from .models import Mascota, Usuario
from .serializer import MascotaSerializer, UsuarioSerializer


def landing_page(request):
    return render(request, 'index.html')


def inicio(request):
    return render(request, 'inicio.html')


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer


class MascotaViewSet(viewsets.ModelViewSet):
    queryset = Mascota.objects.all()
    serializer_class = MascotaSerializer


# ==========================================
# CRUD WEB USUARIOS (CBV)
# ==========================================
class UsuarioListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Usuario
    template_name = 'usuarios/usuario_list.html'
    context_object_name = 'usuarios'
    permission_required = 'Vet_app.view_usuario'


class UsuarioDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Usuario
    template_name = 'usuarios/usuario_detail.html'
    context_object_name = 'usuario'
    permission_required = 'Vet_app.view_usuario'


class UsuarioCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'usuarios/usuario_form.html'
    success_url = reverse_lazy('usuario_list')
    permission_required = 'Vet_app.add_usuario'


class UsuarioUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'usuarios/usuario_form.html'
    success_url = reverse_lazy('usuario_list')
    permission_required = 'Vet_app.change_usuario'


class UsuarioDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Usuario
    template_name = 'usuarios/usuario_confirm_delete.html'
    context_object_name = 'usuario'
    success_url = reverse_lazy('usuario_list')
    permission_required = 'Vet_app.delete_usuario'


# ==========================================
# CRUD WEB MASCOTAS (CBV)
# ==========================================
class MascotaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Mascota
    template_name = 'mascotas/mascotas_list.html'
    context_object_name = 'mascotas'
    permission_required = 'Vet_app.view_mascota'

    def get_queryset(self):
        return Mascota.objects.select_related('usuario')


class MascotaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Mascota
    template_name = 'mascotas/mascota_detail.html'
    context_object_name = 'mascota'
    permission_required = 'Vet_app.view_mascota'


class MascotaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Mascota
    form_class = MascotaForm
    template_name = 'mascotas/mascota_form.html'
    success_url = reverse_lazy('mascota_list')
    permission_required = 'Vet_app.add_mascota'


class MascotaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Mascota
    form_class = MascotaForm
    template_name = 'mascotas/mascota_form.html'
    success_url = reverse_lazy('mascota_list')
    permission_required = 'Vet_app.change_mascota'


class MascotaDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Mascota
    template_name = 'mascotas/mascota_confirm_delete.html'
    context_object_name = 'mascota'
    success_url = reverse_lazy('mascota_list')
    permission_required = 'Vet_app.delete_mascota'
