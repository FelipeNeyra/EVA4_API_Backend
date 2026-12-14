from django.db import models

# Librerías de validación
from django.core.validators import MinLengthValidator

# Catálogos usados para clasificar eventos y asociarles etiquetas.
class Categoria(models.Model):
    id = models.AutoField(db_column='id', primary_key=True)
    nombre = models.CharField(max_length=100, validators=[MinLengthValidator(1)])

    def __str__(self):
        return self.nombre

class Etiqueta(models.Model):
    id = models.AutoField(db_column='id', primary_key=True)
    nombre = models.CharField(max_length=50, validators=[MinLengthValidator(1)])

    def __str__(self):
        return self.nombre

class Evento(models.Model):
    id = models.AutoField(db_column='id', primary_key=True)
    titulo = models.CharField(max_length=200, validators=[MinLengthValidator(3)])
    descripcion = models.TextField(validators=[MinLengthValidator(10)])
    lugar = models.CharField(max_length=150, validators=[MinLengthValidator(1)])
    categoria = models.ForeignKey(
        Categoria,
        # Conserva la integridad: una categoría asociada no puede eliminarse.
        on_delete=models.PROTECT,
        related_name='eventos',
        null=True,
        blank=True
    )
    # Un evento puede tener varias etiquetas o ninguna.
    etiquetas = models.ManyToManyField(
        Etiqueta,
        related_name='eventos',
        blank=True
    )
    # La vista asigna este campo con el username del usuario autenticado.
    organizador = models.TextField(null=True,blank=True)

    def __str__(self):
        return self.titulo

    def clean(self):
        super().clean()
        if self.titulo:
            self.titulo = self.name.titulo()