from typing import List, Optional

from pydantic import BaseModel, Field

from .common import ListaPaginada


class FranjaEntrega(BaseModel):
    codigo: str
    nombre: str
    desde: str = Field(description="Hora de Lima, HH:MM. La franja todavía no tiene fecha propia")
    hasta: str = Field(description="Hora de Lima, HH:MM")


class PedidoResumen(BaseModel):
    id: int
    numero: str
    fecha: Optional[str] = Field(None, description="ISO 8601 en UTC")
    estado: str = Field(description="pendiente · confirmado · entregado · cancelado")
    estado_actualizado_el: Optional[str] = Field(None, description="ISO 8601 en UTC: cuándo pasó al estado actual")
    franja_entrega: Optional[FranjaEntrega] = Field(None, description="null si el cliente no eligió franja")
    motivo_cancelacion: Optional[str] = Field(None, description="Solo si está cancelado y el equipo escribió el motivo")
    sede: Optional[str] = None
    direccion: str = Field(description="Calle y distrito de entrega; vacío si no se eligió dirección")
    direccion_id: Optional[int] = None
    subtotal: float = Field(description="Sin impuestos")
    impuestos: float
    total: float
    envio: float = Field(0.0, description="Costo de envío cobrado, con impuestos")
    descuento: float = Field(0.0, description="Lo que restó el descuento de la app")
    cantidad_items: int


class LineaPedido(BaseModel):
    sku: str
    nombre: str
    cantidad: float
    unidad: str
    precio_unitario: float
    subtotal: float = Field(description="Con impuestos")


class PedidoDetalle(PedidoResumen):
    lineas: List[LineaPedido]


class PedidosOut(ListaPaginada[PedidoDetalle]):
    """Each order comes with its lines: the app shows what it had without a call per order."""
