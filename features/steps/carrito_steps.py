# features/steps/carrito_steps.py
from behave import given, when, then
from app.carrito import Carrito
from app.descuentos import calcular_descuento

@given('tengo un carrito vacio')
def step_carrito_vacio(context):
    context.carrito = Carrito()

@when('agrego el producto "{nombre}" con precio {precio:d} y cantidad {cantidad:d}')
def step_agregar_producto(context, nombre, precio, cantidad):
    for _ in range(cantidad):
        context.carrito.agregar(nombre, precio)

@when('vacio el carrito')
def step_vaciar_carrito(context):
    context.carrito.vaciar()

@when('aplico el codigo de descuento "{codigo}"')
def step_aplicar_descuento(context, codigo):
    context.codigo_descuento = codigo

@then('el carrito tiene {n:d} articulo')
def step_carrito_tiene_1(context, n):
    assert context.carrito.cantidad() == n, \
        f'Esperado {n}, obtenido {context.carrito.cantidad()}'

@then('el carrito tiene {n:d} articulos')
def step_carrito_tiene_n(context, n):
    assert context.carrito.cantidad() == n, \
        f'Esperado {n}, obtenido {context.carrito.cantidad()}'

@then('el total del carrito es {total:d}')
def step_total_carrito(context, total):
    assert context.carrito.total() == total, \
        f'Esperado {total}, obtenido {context.carrito.total()}'

@then('el total con descuento es {total_final:d}')
def step_total_con_descuento(context, total_final):
    resultado = calcular_descuento(context.carrito.total(), context.codigo_descuento)
    assert resultado == pytest.approx(total_final), \
        f'Esperado {total_final}, obtenido {resultado}'
