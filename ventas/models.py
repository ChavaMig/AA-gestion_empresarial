from django.db import models

# Create your models here.
from django.db import models
from django.db.models import Q
from core.models import Cliente, Producto, Estado


class Pedido(models.Model):
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name="pedidos",
    )
    estado = models.ForeignKey(
        Estado,
        on_delete=models.PROTECT,
        related_name="pedidos",
    )
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        help_text="Importe total del pedido (se puede recalcular desde las líneas).",
    )

    class Meta:
        verbose_name = "pedido"
        verbose_name_plural = "pedidos"
        ordering = ["-fecha"]

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente}"


class LineaPedido(models.Model):
    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE,
        related_name="lineas",
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT,
        related_name="lineas_pedido",
    )
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Precio unitario aplicado en esta línea.",
    )
    iva_porcentaje = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        help_text="IVA aplicado en esta línea.",
    )

    class Meta:
        verbose_name = "línea de pedido"
        verbose_name_plural = "líneas de pedido"
        constraints = [
            models.CheckConstraint(
                check=Q(cantidad__gt=0),
                name="linea_pedido_cantidad_positiva",
            ),
        ]

    def __str__(self):
        return f"Línea {self.id} - Pedido #{self.pedido_id} - {self.producto}"

    @property
    def subtotal(self):
        return self.precio_unitario * self.cantidad

    @property
    def total_con_iva(self):
        return self.subtotal * (1 + self.iva_porcentaje / 100)
