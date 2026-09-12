import uuid

import pytest

from entidades import Asignacion, Conjunto, Persona


def test_persona_normaliza_documento_al_construirse():
    p1 = Persona("CC", "1.032.456.789", "Ana", "ana@example.com")
    p2 = Persona("CC", "   1032456789   ", "Ana", "ana@example.com")
    p3 = Persona("CC", "0001032456789", "Ana", "ana@example.com")

    assert p1.numero_documento == "1032456789"
    assert p2.numero_documento == "1032456789"
    assert p3.numero_documento == "1032456789"


def test_persona_genera_id_uuid_unico():
    p1 = Persona("CC", "1032456789", "Ana", "ana@example.com")
    p2 = Persona("CC", "1111111111", "Beto", "beto@example.com")

    assert isinstance(p1.id_persona, uuid.UUID)
    assert p1.id_persona != p2.id_persona


def test_persona_inicia_sin_asignaciones():
    p = Persona("CC", "1032456789", "Ana", "ana@example.com")

    assert p.asignaciones == []


def test_conjunto_guarda_sus_atributos():
    c = Conjunto("C1", "Torres del Rio", "Calle 1", "Facatativa", "Cundinamarca", "residencial")

    assert c.id_conjunto == "C1"
    assert c.nombre == "Torres del Rio"
    assert c.direccion == "Calle 1"
    assert c.ciudad == "Facatativa"
    assert c.departamento == "Cundinamarca"
    assert c.tipo == "residencial"


def test_asignacion_guarda_persona_y_conjunto():
    p = Persona("CC", "1032456789", "Ana", "ana@example.com")
    c = Conjunto("C1", "Torres del Rio", "Calle 1", "Facatativa", "Cundinamarca", "residencial")

    a = Asignacion(p, c, "residente")

    assert a.persona is p
    assert a.conjunto is c
    assert a.rol == "residente"


def test_asignacion_rechaza_rol_fuera_de_la_lista_cerrada():
    p = Persona("CC", "1032456789", "Ana", "ana@example.com")
    c = Conjunto("C1", "Torres del Rio", "Calle 1", "Facatativa", "Cundinamarca", "residencial")

    with pytest.raises(ValueError):
        Asignacion(p, c, "presidente")


def test_asignacion_se_registra_sola_en_la_persona():
    p = Persona("CC", "1032456789", "Ana", "ana@example.com")
    c = Conjunto("C1", "Torres del Rio", "Calle 1", "Facatativa", "Cundinamarca", "residencial")

    a = Asignacion(p, c, "residente")

    assert a in p.asignaciones
    assert len(p.asignaciones) == 1


def test_una_persona_puede_tener_asignaciones_en_varios_conjuntos():
    vigilante = Persona("CC", "1032456789", "Beto", "beto@example.com")
    conjunto_donde_vive = Conjunto("A", "Torres del Rio", "Calle 1", "Facatativa", "Cundinamarca", "residencial")
    conjunto_donde_trabaja = Conjunto("B", "El Mirador", "Calle 2", "Facatativa", "Cundinamarca", "residencial")

    Asignacion(vigilante, conjunto_donde_vive, "residente")
    Asignacion(vigilante, conjunto_donde_trabaja, "vigilancia")

    assert len(vigilante.asignaciones) == 2
    assert vigilante.asignaciones[0].conjunto is conjunto_donde_vive
    assert vigilante.asignaciones[1].conjunto is conjunto_donde_trabaja
