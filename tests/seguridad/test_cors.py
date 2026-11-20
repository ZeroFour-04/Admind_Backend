"""CORS: solo el origen del frontend puede leer la API desde un navegador.

Hoy el navegador no llama a la API (lo hace el servidor del frontend), así que estas pruebas
cuidan la puerta de atrás: que el JavaScript de otro sitio no pueda leer las respuestas.
"""
from django.test import Client, override_settings

FRONT = "http://127.0.0.1:8001"
AJENO = "https://otro-sitio.example"
RUTA = "/auth/conjuntos/"


def _preflight(origen):
    return Client().options(
        RUTA,
        HTTP_ORIGIN=origen,
        HTTP_ACCESS_CONTROL_REQUEST_METHOD="GET",
        HTTP_ACCESS_CONTROL_REQUEST_HEADERS="authorization",
    )


@override_settings(CORS_ALLOWED_ORIGINS=[FRONT])
def test_preflight_del_front_recibe_permiso():
    respuesta = _preflight(FRONT)

    assert respuesta.status_code == 200
    assert respuesta["Access-Control-Allow-Origin"] == FRONT
    assert "authorization" in respuesta["Access-Control-Allow-Headers"].lower()


@override_settings(CORS_ALLOWED_ORIGINS=[FRONT])
def test_preflight_de_otro_sitio_no_recibe_permiso():
    respuesta = _preflight(AJENO)

    assert "Access-Control-Allow-Origin" not in respuesta


@override_settings(CORS_ALLOWED_ORIGINS=[FRONT])
def test_peticion_de_otro_sitio_no_trae_cabecera_cors_aunque_falle():
    # Sin token la API responde 401; el navegador del otro sitio ni siquiera puede leer eso.
    respuesta = Client().get(RUTA, HTTP_ORIGIN=AJENO)

    assert respuesta.status_code == 401
    assert "Access-Control-Allow-Origin" not in respuesta


@override_settings(CORS_ALLOWED_ORIGINS=[FRONT])
def test_respuesta_de_error_al_front_tambien_trae_cabecera():
    # El middleware va antes de CommonMiddleware: un 401 al front sí se puede leer y mostrar.
    respuesta = Client().get(RUTA, HTTP_ORIGIN=FRONT)

    assert respuesta.status_code == 401
    assert respuesta["Access-Control-Allow-Origin"] == FRONT


def test_no_se_permiten_credenciales_ni_comodin():
    from django.conf import settings

    assert settings.CORS_ALLOW_CREDENTIALS is False
    assert "*" not in settings.CORS_ALLOWED_ORIGINS
    assert not getattr(settings, "CORS_ALLOW_ALL_ORIGINS", False)
