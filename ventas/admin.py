from django.contrib import admin
from .models import Pedido, LineaPedido


class LineaPedidoInline(admin.TabularInline):
    model = LineaPedido
    extra = 1


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "estado", "fecha", "total")
    search_fields = ("cliente__nombre", "cliente__nif")
    list_filter = ("estado", "fecha")
    date_hierarchy = "fecha"
    inlines = [LineaPedidoInline]


@admin.register(LineaPedido)
class LineaPedidoAdmin(admin.ModelAdmin):
    list_display = ("id", "pedido", "producto", "cantidad", "precio_unitario", "iva_porcentaje")
    search_fields = ("producto__nombre", "producto__sku", "pedido__id")
    list_filter = ("producto",)
