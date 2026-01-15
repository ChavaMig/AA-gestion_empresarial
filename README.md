# MiniERP – Modelado de Datos (Fase 1)

## 1.1 Justificación del Modelo

El MiniERP se basa en dos tipos de entidades: **Maestras** (datos estables) y **Transaccionales** (movimientos o registros del negocio).

###  Entidades Maestras

1. **Cliente** 
   Contiene la información básica del cliente: nombre, NIF, dirección, email, etc.  
   Es un dato estable y reutilizable por múltiples pedidos.

2. **Producto**  
   Define el catálogo de artículos disponibles para la venta.  
   Incluye campos naturales como el SKU, nombre, precio base e IVA.  
   Su información se consulta desde las líneas de pedido.

3. **EstadoPedido**  
   Contiene los diferentes estados del ciclo de vida de un pedido:  
   - BORRADOR  
   - CONFIRMADO  
   - FACTURADO  
   - COBRADO  
   Es un catálogo estático que controla el flujo del pedido.


###  Entidades Transaccionales

1. **Pedido** (Cabecera)  
   Representa una operación comercial.  
   Contiene referencias al cliente, fecha, estado y total.  
   Resume la venta y agrupa sus líneas asociadas.

2. **LineaPedido** (Detalle)  
   Cada línea corresponde a un producto vendido, con precio, IVA y cantidad.  
   Es hija del pedido y contiene un "snapshot" del precio/IVA en el momento de la venta.



## 1.1 Relaciones y Cardinalidades

Las relaciones del modelo son las siguientes:

- **Cliente 1 — N Pedido**  
  Un cliente puede tener muchos pedidos; un pedido pertenece a un único cliente.

- **EstadoPedido 1 — N Pedido**  
  Un estado puede aplicarse a muchos pedidos, pero cada pedido tiene solo un estado activo.

- **Pedido 1 — N LineaPedido**  
  Cada pedido tiene múltiples líneas de detalle; cada línea pertenece a un único pedido.

- **Producto 1 — N LineaPedido**  
  Un producto puede aparecer en muchas líneas de distintos pedidos; cada línea hace referencia a un único producto.

---

## 1.2 Diagrama Entidad–Relación (ER)

El siguiente diagrama representa las tablas principales, sus relaciones, claves primarias y claves foráneas.



    CLIENTE 1:N PEDIDO : realiza
    ESTADO_PEDIDO 1:N PEDIDO : tiene
    PEDIDO 1:N LINEA_PEDIDO : contiene
    PRODUCTO 1:N LINEA_PEDIDO : se_incluye_en

    CLIENTE {
        int id PK
        string nombre
        string nif UNIQUE
        string email
        string telefono
    }

    PRODUCTO {
        int id PK
        string sku UNIQUE
        string nombre
        decimal precio_base
        decimal iva_porcentaje
    }

    ESTADO_PEDIDO {
        int id PK
        string codigo UNIQUE
        string nombre
    }

    PEDIDO {
        int id PK
        datetime fecha
        decimal total
        int cliente_id FK
        int estado_id FK
    }

    LINEA_PEDIDO {
        int id PK
        int pedido_id FK
        int producto_id FK
        int cantidad CHECK("> 0")
        decimal precio_unitario
        decimal iva_porcentaje
    }
