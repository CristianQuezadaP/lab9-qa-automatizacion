# Lab 9 - Automatizacion de Pruebas y Gestion de Defectos

## Preguntas

### k) Lineas sin cubrir en el primer reporte
Al ejecutar el primer reporte de cobertura, las lineas sin cubrir correspondian
principalmente al bloque de validacion de total negativo en `descuentos.py` (que
aun no existia) y al raise de precio negativo en `carrito.py`. Esto ocurre porque
el test parametrizado detecta el BUG 1 (falta de validacion) y el test de excepcion
no puede pasar hasta que se corrija el codigo.

### l) Cobertura 100% no garantiza ausencia de bugs
No. En este laboratorio, `descuentos.py` tenia 100% de cobertura de sentencias
(la linea `return total * porcentaje` se ejecutaba), pero el resultado era
incorrecto: devuelve `total * porcentaje` en vez de `total - (total * porcentaje)`.
La cobertura mide si las lineas se ejecutan, no si producen el resultado correcto.

### o) Severidad de cada bug
- **BUG-LAB9-001** (formula incorrecta): severidad HIGH. Afecta directamente el
  calculo de precios, provocando cobros erroneos en produccion.
- **BUG-LAB9-002** (falta validacion negativo): severidad MEDIUM. Permite entradas
  invalidas pero solo genera resultados erroneos en casos borde poco frecuentes.

### p) Diferencia entre Severidad y Prioridad
- **Severidad**: impacto tecnico del bug en el sistema.
- **Prioridad**: urgencia de negocio para corregirlo.
Ejemplo: un bug en el modulo de reportes historicos puede tener severidad HIGH
(datos incorrectos) pero prioridad P3 si los reportes solo se usan una vez al mes.
Inversamente, un error de ortografia en la pagina de inicio tiene severidad LOW
pero puede tener prioridad P1 si hay una campana de marketing activa.
