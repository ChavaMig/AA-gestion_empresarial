from django.contrib import admin
from .models import Cliente, Producto, Estado


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "nif", "email", "telefono", "ciudad")
    search_fields = ("nombre", "nif", "email")
    list_filter = ("ciudad", "pais")


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("sku", "nombre", "precio_base", "iva_porcentaje")
    search_fields = ("sku", "nombre")
    list_filter = ("iva_porcentaje",)


@admin.register(Estado)
class EstadoAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nombre")
    search_fields = ("codigo", "nombre")
