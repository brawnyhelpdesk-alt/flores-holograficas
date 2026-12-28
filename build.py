#!/usr/bin/env python3
"""Construye una colección personalizada. Creado por Wilson Brawny."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
from getpass import getpass
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent
SCENES = ROOT / "src" / "scenes"
ITERATIONS = 240_000
SPECIES = ("rose", "tulip", "lily", "sunflower")
MARKER = "__GIFT_LABEL_JS__"


def derive_key(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS, 32)


def javascript_string(value: str) -> str:
    # Evita que el nombre pueda cerrar una etiqueta <script> o convertirse en HTML.
    return json.dumps(value, ensure_ascii=True).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def make_bundle(name: str) -> dict:
    if not name.strip() or len(name) > 40:
        raise ValueError("Escribe un nombre de 1 a 40 caracteres.")
    literal = javascript_string(name.strip())
    def load(path: Path) -> str:
        raw = path.read_text(encoding="utf-8")
        if raw.count(MARKER) != 1:
            raise ValueError(f"Marcador de nombre inválido en {path.name}")
        return raw.replace(MARKER, literal)

    bundle = {
        "rose": {
            "webgl": load(SCENES / "rose-webgl.html"),
            "canvas": load(SCENES / "rose-canvas.html"),
        }
    }
    for flower in SPECIES[1:]:
        webgl = load(SCENES / f"{flower}.html")
        if webgl.count("const FORCE_CANVAS=false;") != 1:
            raise ValueError(f"Selector de renderizador inválido para {flower}")
        bundle[flower] = {
            "webgl": webgl,
            "canvas": webgl.replace("const FORCE_CANVAS=false;", "const FORCE_CANVAS=true;"),
        }
    return bundle


def encrypt(bundle: dict, password: str) -> bytes:
    if len(password) < 12 or password != password.strip():
        raise ValueError("Usa una clave de al menos 12 caracteres y sin espacios al inicio o al final.")
    salt, nonce = os.urandom(16), os.urandom(12)
    plaintext = json.dumps(bundle, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    payload = salt + nonce + AESGCM(derive_key(password, salt)).encrypt(nonce, plaintext, None)
    if decrypt(payload, password) != bundle:
        raise RuntimeError("Falló la comprobación del cifrado.")
    return payload


def decrypt(payload: bytes, password: str) -> dict:
    salt, nonce = payload[:16], payload[16:28]
    plaintext = AESGCM(derive_key(password, salt)).decrypt(nonce, payload[28:], None)
    return json.loads(plaintext)


def build(name: str, password: str, output: Path = ROOT / "dist") -> Path:
    output = output.resolve()
    payload = encrypt(make_bundle(name), password)
    output.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "src" / "index.html", output / "index.html")
    shutil.copyfile(ROOT / "src" / "_headers", output / "_headers")
    shutil.copyfile(ROOT / "assets" / "gift-type.ttf", output / "gift-type.ttf")
    shutil.copyfile(ROOT / "assets" / "font-license.txt", output / "font-license.txt")
    (output / "gift.bin").write_bytes(payload)
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", help="Nombre del destinatario. Si no se indica, se pide de forma interactiva.")
    args = parser.parse_args()
    name = args.name if args.name is not None else input("Nombre que llevará la etiqueta: ")
    password = getpass("Nueva clave privada (mínimo 12 caracteres): ")
    if password != getpass("Confirma la clave: "):
        parser.error("Las claves no coinciden.")
    try:
        output = build(name, password)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Sitio listo: {output}")
    print("Ejecuta: python -m http.server 8000 --directory dist")
    print("No subas dist/ ni la clave al repositorio de la plantilla.")


if __name__ == "__main__":
    main()
