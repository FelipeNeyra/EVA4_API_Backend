from django.db import models

# Librerías de validación
from django.core.validators import MinLengthValidator

# Create your models here.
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