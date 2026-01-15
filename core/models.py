from django.db import models

# Create your models here.
from django.db import models


class Cliente(models.Model):
    nombre = models.CharField(max_length=200)
    nif = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True, null=True)
    telefono = models.CharField(max_length=30, blank=True, null=True)
    direccion = models.CharField(max_length=255, blank=True, null=True)
    ciudad = models.CharField(max_length=100, blank=True, null=True)
    cp = models.CharField("código postal", max_length=10, blank=True, null=True)
    pais = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        verbose_name = "cliente"
        verbose_name_plural = "clientes"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} ({self.nif})"


class Producto(models.Model):
    sku = models.CharField(
        "SKU",
        max_length=50,
        unique=True,
        help_text="Identificador único del producto",
    )
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    precio_base = models.DecimalField(max_digits=10, decimal_places=2)
    iva_porcentaje = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        help_text="Porcentaje de IVA (ej. 21.00)",
    )

    class Meta:
        verbose_name = "producto"
        verbose_name_plural = "productos"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.sku} - {self.nombre}"


class Estado(models.Model):
    class Codigo(models.TextChoices):
        BORRADOR = "BORRADOR", "Borrador"
        CONFIRMADO = "CONFIRMADO", "Confirmado"
        FACTURADO = "FACTURADO", "Facturado"
        COBRADO = "COBRADO", "Cobrado"

    codigo = models.CharField(
        max_length=20,
        choices=Codigo.choices,
        unique=True,
    )
    nombre = models.CharField(max_length=100)

    class Meta:
        verbose_name = "estado de pedido"
        verbose_name_plural = "estados de pedido"
        ordering = ["codigo"]

    def __str__(self):
        return self.nombre
