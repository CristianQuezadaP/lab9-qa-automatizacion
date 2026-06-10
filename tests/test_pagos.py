# tests/test_pagos.py
#
# f) Usar la PasarelaPago real en tests automaticos es incorrecto porque:
#    - Generaria cobros reales a tarjetas/cuentas durante cada ejecucion.
#    - Los tests dependerian de disponibilidad de red/servicio externo (no deterministas).
#    - Violaria el principio de aislamiento: un test unitario solo debe probar UNA unidad.
#
# g) Stub vs Mock:
#    - Stub: devuelve respuestas predefinidas sin verificar como fue llamado.
#    - Mock: ademas verifica que fue llamado con los argumentos correctos (assert_called_*).
#    En test_pago_exitoso_retorna_txn_id usamos el MagicMock como STUB,
#    porque solo nos interesa el valor de retorno, no verificar la llamada.

import pytest
from unittest.mock import MagicMock
from app.pagos import ProcesadorPago

@pytest.fixture
def procesador_con_mock():
    """Fixture que provee ProcesadorPago con pasarela mockeada."""
    mock_pasarela = MagicMock()
    mock_pasarela.cobrar.return_value = {"estado": "ok", "txn_id": "TXN-TEST-001"}
    return ProcesadorPago(pasarela=mock_pasarela), mock_pasarela

def test_pago_exitoso_retorna_txn_id(procesador_con_mock):
    procesador, mock_pasarela = procesador_con_mock
    resultado = procesador.procesar(monto=150.0, cliente="ana@mail.com")
    assert resultado["txn_id"] == "TXN-TEST-001"
    assert resultado["estado"] == "ok"

def test_pago_llama_pasarela_con_monto_correcto(procesador_con_mock):
    procesador, mock_pasarela = procesador_con_mock
    procesador.procesar(monto=250.0, cliente="ana@mail.com")
    mock_pasarela.cobrar.assert_called_once_with(monto=250.0)

def test_pago_sin_duplicados(procesador_con_mock):
    """Verifica que no se realizan cobros duplicados."""
    procesador, mock_pasarela = procesador_con_mock
    procesador.procesar(monto=100.0, cliente="juan@mail.com")
    assert mock_pasarela.cobrar.call_count == 1

def test_pago_falla_cuando_pasarela_lanza_excepcion():
    mock_pasarela = MagicMock()
    mock_pasarela.cobrar.side_effect = ConnectionError("Pasarela no disponible")
    procesador = ProcesadorPago(pasarela=mock_pasarela)
    with pytest.raises(ConnectionError):
        procesador.procesar(monto=50.0, cliente="luis@mail.com")
