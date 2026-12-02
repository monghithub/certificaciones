"""Scripts de operación (ops/): despliegue con vuelta atrás, copia diaria, retención y réplica en titan.

Se ejecutan de verdad con `docker`, `ssh` y `scp` falsos en el PATH que registran lo que se les pide.
"""
import os
import sqlite3
import subprocess
from datetime import datetime
from pathlib import Path

import pytest

from ops.podar import sobrantes

RAIZ = Path(__file__).resolve().parent.parent
BUENO = "sha256:" + "a" * 64
MALO = "sha256:" + "b" * 64
ANTERIOR = "ghcr.io/monghithub/certificaciones@sha256:" + "0" * 64

DOCKER = r'''#!/usr/bin/env python3
import io, os, sys, tarfile
from pathlib import Path
args = sys.argv[1:]
t = " ".join(args)
estado = Path(os.environ["FALSO_ESTADO"])
with open(estado / "docker.log", "a") as f:
    f.write(t.split(" -c ")[0] + "\n")
imagen = next((l[7:] for l in Path(".env").read_text().splitlines() if l.startswith("IMAGEN=")), "") if Path(".env").exists() else ""
migrada = estado / "migrada"
if "copia.db" in t:                       # copia en línea
    sys.stdout.buffer.write(Path(os.environ["FALSO_BASE"]).read_bytes())
elif "version_num" in t:
    print("0004" if migrada.exists() else "0003")
elif "tar -cf" in t:
    b = io.BytesIO(); tarfile.open(fileobj=b, mode="w").close(); sys.stdout.buffer.write(b.getvalue())
elif "restaurar.db" in t:
    sys.stdin.buffer.read(); migrada.unlink(missing_ok=True)
elif args[:2] == ["compose", "up"] and os.environ.get("FALSO_MALA", "-") in imagen:
    if os.environ.get("FALSO_MIGRA"):
        migrada.touch()
    sys.exit(1)
'''


def base(ruta: Path, usuarios: int = 1) -> Path:
    c = sqlite3.connect(ruta)
    c.executescript("create table alembic_version (version_num text); insert into alembic_version values ('0003');"
                    "create table usuario (id int); create table progreso_lectura (id int); create table intento (id int);")
    c.executemany("insert into usuario values (?)", [(i,) for i in range(usuarios)])
    c.commit()
    c.close()
    return ruta


@pytest.fixture
def entorno(tmp_path):
    """Una instalación falsa: repositorio con .env, directorio de copias y docker falso."""
    app = tmp_path / "app"
    (app / "scripts").mkdir(parents=True)
    (app / "ops").mkdir()
    for f in ("scripts/copia_consola.sh", "ops/podar.py"):
        (app / f).write_bytes((RAIZ / f).read_bytes())
        (app / f).chmod(0o755)
    (app / ".env").write_text(f"SECRET_KEY=x\nIMAGEN={ANTERIOR}\n")
    binarios = tmp_path / "bin"
    binarios.mkdir()
    (binarios / "docker").write_text(DOCKER)
    (binarios / "docker").chmod(0o755)
    estado = tmp_path / "estado"
    estado.mkdir()
    env = {**os.environ, "PATH": f"{binarios}:{os.environ['PATH']}", "CURSO_APP": str(app),
           "CURSO_COPIAS": str(tmp_path / "copias"), "FALSO_ESTADO": str(estado),
           "FALSO_BASE": str(base(tmp_path / "base.db")), "HOME": str(tmp_path)}
    env.pop("SSH_ORIGINAL_COMMAND", None)
    return {"app": app, "env": env, "estado": estado, "copias": tmp_path / "copias", "tmp": tmp_path}


def ejecutar(script, entorno, *args, **env):
    return subprocess.run([str(RAIZ / script), *args], env={**entorno["env"], **env}, capture_output=True, text=True)


def imagen(entorno):
    return [l for l in (entorno["app"] / ".env").read_text().splitlines() if l.startswith("IMAGEN=")][0][7:]


def llamadas(entorno):
    log = entorno["estado"] / "docker.log"
    return log.read_text() if log.exists() else ""


# --- desplegar -------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("orden", ["", "sha256:abc", "ls", BUENO + "; rm -rf /", f"{BUENO} otra", "latest"])
def test_desplegar_rechaza_lo_que_no_es_un_resumen(entorno, orden):
    r = ejecutar("ops/atlas/desplegar.sh", entorno, SSH_ORIGINAL_COMMAND=orden)
    assert r.returncode != 0 and "resumen" in r.stderr
    assert llamadas(entorno) == ""


@pytest.mark.parametrize("linea", ["ACCESO_LIBRE_USUARIO=admin", "export ACCESO_LIBRE_USUARIO='admin'"])
def test_desplegar_se_niega_con_acceso_libre(entorno, linea):
    with open(entorno["app"] / ".env", "a") as f:
        f.write(linea + "\n")
    r = ejecutar("ops/atlas/desplegar.sh", entorno, SSH_ORIGINAL_COMMAND=BUENO)
    assert r.returncode != 0 and "ACCESO_LIBRE_USUARIO" in r.stderr
    assert llamadas(entorno) == "" and imagen(entorno) == ANTERIOR


def test_desplegar_admite_acceso_libre_vacio(entorno):
    with open(entorno["app"] / ".env", "a") as f:
        f.write('ACCESO_LIBRE_USUARIO=""\n')
    assert ejecutar("ops/atlas/desplegar.sh", entorno, SSH_ORIGINAL_COMMAND=BUENO).returncode == 0


def test_desplegar_bien(entorno):
    r = ejecutar("ops/atlas/desplegar.sh", entorno, SSH_ORIGINAL_COMMAND=BUENO)
    assert r.returncode == 0, r.stderr
    assert imagen(entorno) == f"ghcr.io/monghithub/certificaciones@{BUENO}"
    assert len(list((entorno["copias"] / "despliegues").glob("consola-*.db"))) == 1
    assert "pull -q" in llamadas(entorno)


def test_desplegar_sin_copia_valida_no_cambia_nada(entorno):
    r = ejecutar("ops/atlas/desplegar.sh", entorno, SSH_ORIGINAL_COMMAND=BUENO,
                 FALSO_BASE=str(base(entorno["tmp"] / "vacia.db", usuarios=0)))
    assert r.returncode != 0 and "copia previa" in r.stderr
    assert imagen(entorno) == ANTERIOR and "pull" not in llamadas(entorno)


def test_version_que_no_arranca_vuelve_a_la_anterior(entorno):
    r = ejecutar("ops/atlas/desplegar.sh", entorno, SSH_ORIGINAL_COMMAND=MALO, FALSO_MALA=MALO)
    assert r.returncode != 0 and "deshecho" in r.stderr
    assert imagen(entorno) == ANTERIOR
    assert "restauro" not in r.stderr


def test_version_que_migra_y_no_arranca_restaura_la_base(entorno):
    r = ejecutar("ops/atlas/desplegar.sh", entorno, SSH_ORIGINAL_COMMAND=MALO, FALSO_MALA=MALO, FALSO_MIGRA="1")
    assert r.returncode != 0 and "restauro la copia previa" in r.stderr
    assert imagen(entorno) == ANTERIOR
    assert not (entorno["estado"] / "migrada").exists()


# --- copia diaria y retención ----------------------------------------------------------------------------------------

def test_copia_diaria_una_al_dia(entorno):
    assert ejecutar("ops/atlas/copia-diaria.sh", entorno).returncode == 0
    assert ejecutar("ops/atlas/copia-diaria.sh", entorno).returncode == 0
    copias = list(entorno["copias"].glob(f"consola-{datetime.now():%Y%m%d}-*.db"))
    assert len(copias) == 1 and oct(copias[0].stat().st_mode)[-3:] == "600"


def test_copia_diaria_vacia_se_descarta(entorno):
    r = ejecutar("ops/atlas/copia-diaria.sh", entorno, FALSO_BASE=str(base(entorno["tmp"] / "vacia.db", usuarios=0)))
    assert r.returncode != 0
    assert list(entorno["copias"].glob("consola-*")) == []


def test_retencion():
    diarias = [f"consola-2026{m:02d}{d:02d}-0{h}0000.db" for m in range(1, 13) for d in range(1, 29) for h in (1, 2)]
    borrar = set(sobrantes(diarias + ["otra.db", "antes-de-restaurar-1.tar"]))
    quedan = set(diarias) - borrar
    assert "consola-20261228-020000.db" in quedan and "consola-20261228-010000.db" in borrar
    # 30 días (diciembre y el final de noviembre) y la última copia de cada mes de enero a octubre
    assert len(quedan) == 30 + 10
    assert "consola-20260128-020000.db" in quedan
    assert not borrar & {"otra.db", "antes-de-restaurar-1.tar"}


def test_retencion_sin_copias_nuevas_no_borra():
    viejas = [f"consola-2025010{d}-000000.db" for d in range(1, 6)]
    assert sobrantes(viejas) == []


# --- réplica en titan ------------------------------------------------------------------------------------------------

@pytest.fixture
def servidor(entorno):
    remoto = entorno["tmp"] / "remoto"
    remoto.mkdir()
    binarios = Path(entorno["env"]["PATH"].split(":")[0])
    (binarios / "ssh").write_text(f"#!/bin/sh\n[ -e {remoto}/apagado ] && exit 255\nls {remoto}\n")
    (binarios / "scp").write_text(f'#!/bin/sh\nfor a; do o=$p; p=$a; done\ncp "{remoto}/${{o##*/}}" "$p"\n')
    for b in ("ssh", "scp"):
        (binarios / b).chmod(0o755)
    return remoto


def test_titan_trae_las_que_faltan_y_no_borra(entorno, servidor):
    base(servidor / "consola-20261201-030000.db")
    (servidor / "consola-20261202-030000.db").write_text("dañada")
    (servidor / "consola-x.db; rm -rf ~").write_text("x")
    destino = entorno["tmp"] / "local"
    destino.mkdir()
    (destino / "consola-20250101-000000.db").write_text("antigua")
    r = ejecutar("ops/titan/traer-copias.sh", entorno, "atlas", str(destino))
    assert r.returncode == 1
    assert sorted(f.name for f in destino.iterdir()) == ["consola-20250101-000000.db", "consola-20261201-030000.db"]
    assert ejecutar("ops/titan/traer-copias.sh", entorno, "atlas", str(destino)).returncode == 1  # la dañada sigue mal


def test_titan_con_servidor_apagado(entorno, servidor):
    (servidor / "apagado").touch()
    r = ejecutar("ops/titan/traer-copias.sh", entorno, "atlas", str(entorno["tmp"] / "local"))
    assert r.returncode == 0 and "no responde" in r.stdout


def test_la_imagen_publicada_excluye_material_privado():
    ignorados = (RAIZ / ".dockerignore").read_text().split()
    assert {"**/libros.yaml", "**/libros-md", "**/.env", "**/*.db*", ".env"} <= set(ignorados)
    assert "cursos" not in ignorados  # los cursos van dentro de la imagen publicada
