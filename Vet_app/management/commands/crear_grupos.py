from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.core.management.base import BaseCommand
from Vet_app.models import Mascota, Usuario


class Command(BaseCommand):
    help = 'Crea los grupos y permisos iniciales para Vet_app'

    def handle(self, *args, **options):
        ct_usuario = ContentType.objects.get_for_model(Usuario)
        ct_mascota = ContentType.objects.get_for_model(Mascota)

        perms_usuario = Permission.objects.filter(content_type=ct_usuario)
        perms_mascota = Permission.objects.filter(content_type=ct_mascota)

        recepcion, _ = Group.objects.get_or_create(name='Recepcionista')
        recepcion.permissions.set(list(perms_usuario) + list(perms_mascota))

        lectura, _ = Group.objects.get_or_create(name='Lectura')
        lectura.permissions.set(
            Permission.objects.filter(
                content_type__in=[ct_usuario, ct_mascota],
                codename__startswith='view_',
            )
        )

        self.stdout.write(self.style.SUCCESS('Grupos y permisos configurados correctamente.'))