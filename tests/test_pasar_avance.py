import sqlite3

import pytest

from scripts.pasar_avance import pasar

ESQUEMA = """
create table usuario (id integer primary key, username text, rol text);
create table matricula (id integer primary key, usuario_id int, curso text, creado text);
create table progreso_lectura (id integer primary key, usuario_id int, curso text, modulo text, seccion text,
  completada int, actualizado text);
create table intento (id integer primary key, usuario_id int);
create table consulta (id integer primary key, usuario_id int, curso text, pregunta_id text, creada text);
create table consulta_mensaje (id integer primary key, consulta_id int);
insert into usuario values (1, 'admin', 'admin'), (2, 'ana', 'estudiante');
insert into matricula values (1, 2, 'c', '2026-01-01');
insert into progreso_lectura values (1, 1, 'c', 'm', 'a', 1, '2026-01-01'), (2, 1, 'c', 'm', 'b', 1, '2026-01-02'),
  (3, 2, 'c', 'm', 'b', 0, '2026-01-01'), (4, 2, 'c', 'm', 'd', 0, '2026-01-01');
insert into intento values (1, 1), (2, 1);
insert into consulta values (1, 1, 'c', 'p', '2026-01-01'), (2, 2, 'c', 'p', '2026-01-02');
insert into consulta_mensaje values (1, 1), (2, 2);
"""


@pytest.fixture
def copia(tmp_path):
    f = tmp_path / "copia.db"
    c = sqlite3.connect(f)
    c.executescript(ESQUEMA)
    c.close()
    return f


def test_pasa_todo_y_no_toca_la_copia(copia, tmp_path):
    original = copia.read_bytes()
    r = pasar(str(copia), "admin", "ana", str(tmp_path / "s.db"), admin=True)
    assert copia.read_bytes() == original
    assert r == {"matricula": (1, 1, 0), "progreso_lectura": (4, 3, 1), "consulta": (2, 1, 1), "intento": (2, 2, 0)}
    c = sqlite3.connect(tmp_path / "s.db")
    # el repetido conserva la fecha más antigua y sigue completado
    assert c.execute("select completada, actualizado from progreso_lectura where seccion='b'").fetchall() == [(1, "2026-01-01")]
    assert c.execute("select consulta_id from consulta_mensaje").fetchall() == [(1,), (1,)]
    assert c.execute("select rol from usuario where username='ana'").fetchone() == ("admin",)


def test_sin_admin_no_cambia_el_rol(copia, tmp_path):
    pasar(str(copia), "admin", "ana", str(tmp_path / "s.db"))
    assert sqlite3.connect(tmp_path / "s.db").execute("select rol from usuario where id=2").fetchone() == ("estudiante",)


@pytest.mark.parametrize("origen,destino", [("admin", "nadie"), ("nadie", "ana"), ("ana", "ana")])
def test_usuarios_no_validos(copia, tmp_path, origen, destino):
    with pytest.raises(ValueError):
        pasar(str(copia), origen, destino, str(tmp_path / "s.db"))
    assert not (tmp_path / "s.db").exists()


def test_no_sobrescribe(copia, tmp_path):
    (tmp_path / "s.db").write_text("x")
    with pytest.raises(ValueError):
        pasar(str(copia), "admin", "ana", str(tmp_path / "s.db"))
    assert (tmp_path / "s.db").read_text() == "x"
