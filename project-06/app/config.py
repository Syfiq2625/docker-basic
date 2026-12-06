"""Konfigurasi aplikasi.

Setiap nilai dibaca dari environment variable. Khusus secret, ada pola `_FILE`:
kalau NAMA_FILE di-set, isi file itu yang dipakai (cocok dengan Docker secrets).
"""

import os


def read_setting(name: str, default: str | None = None) -> str | None:
    file_path = os.environ.get(f"{name}_FILE")
    if file_path:
        with open(file_path, encoding="utf-8") as f:
            return f.read().strip()
    return os.environ.get(name, default)


class Config:
    APP_NAME = read_setting("APP_NAME", "belajar-docker-ci")
    PORT = int(read_setting("PORT", "8080"))
    API_KEY = read_setting("API_KEY")
    DB_PASSWORD = read_setting("DB_PASSWORD")
