# belajar-docker-ci

Project kecil (Flask) untuk latihan menulis **Dockerfile** dan **CI** (GitHub Actions).
Aplikasinya sudah jadi, Dockerfile dan CI sengaja belum ada: itu bagianmu.
Belum ada CD dan docker-compose.

## Isi project

```
app/main.py          # endpoint Flask
app/config.py        # baca config dari env var / file (pola *_FILE)
tests/               # test pytest
requirements.txt     # dependency runtime (Flask, gunicorn)
requirements-dev.txt # + pytest, ruff (untuk CI)
pyproject.toml       # konfigurasi ruff & pytest
```

## Endpoint

| Endpoint | Fungsi |
|---|---|
| `GET /` | pesan sambutan |
| `GET /health` | cek kesehatan (untuk HEALTHCHECK) |
| `GET /api/greet?name=X` | sapaan |
| `GET /api/secret-check` | menunjukkan apakah `API_KEY` dan `DB_PASSWORD` terbaca (isinya tidak ditampilkan) |

## Jalankan lokal tanpa Docker (untuk memastikan app jalan)

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
ruff check .
python -m app.main                 # buka http://localhost:8080/health
```

Perintah production (yang dipakai di container):

```bash
gunicorn --bind 0.0.0.0:8080 app.main:app
```

## Tugas 1: Dockerfile

Buat `Dockerfile` dan `.dockerignore` di root. Checklist:

- [ ] Base image `python:3.12-slim`
- [ ] `COPY requirements.txt` dulu, `pip install`, baru `COPY` source (supaya cache efektif)
- [ ] Pakai `--no-cache-dir` pada pip
- [ ] Buat user non-root (UID tetap, misal 1001), `chown`, lalu `USER` sebelum `CMD`
- [ ] Jalankan dengan gunicorn di port **8080** (non-root tidak boleh port 80)
- [ ] `EXPOSE 8080` dan `HEALTHCHECK` ke `/health`
- [ ] `.dockerignore`: `.git`, `.venv`, `__pycache__`, `.env`, `secrets/`, `tests/`
- [ ] Tidak ada secret di `ENV`, `ARG`, atau `COPY`

Uji:

```bash
docker build -t belajar-docker-ci:dev .
docker run --rm -p 8080:8080 belajar-docker-ci:dev
curl localhost:8080/health

# cek non-root (harus bukan "root")
docker run --rm belajar-docker-ci:dev whoami

# uji secret lewat runtime, bukan lewat image
mkdir secrets && echo "rahasia-db" > secrets/db_password.txt
docker run --rm -p 8080:8080 \
  -v "$PWD/secrets/db_password.txt:/run/secrets/db_password:ro" \
  -e DB_PASSWORD_FILE=/run/secrets/db_password \
  -e API_KEY=abc123 \
  belajar-docker-ci:dev
curl localhost:8080/api/secret-check   # keduanya harus true
```

Cek bahwa tidak ada secret bocor: `docker history belajar-docker-ci:dev`

## Tugas 2: CI (GitHub Actions)

Buat `.github/workflows/ci.yml`. Checklist:

- [ ] Trigger: `push` dan `pull_request` ke branch `main`
- [ ] Job **lint**: setup Python 3.12 (dengan cache pip), install `requirements-dev.txt`, jalankan `ruff check .`
- [ ] Job **test**: jalankan `pytest` (boleh `needs: lint`)
- [ ] Job **docker-build**: build image dengan `docker/build-push-action` (`push: false`), pakai cache GitHub Actions (`cache-from/cache-to: type=gha`)
- [ ] Setelah build, jalankan container dan `curl` ke `/health` sebagai smoke test
- [ ] Set `permissions: contents: read` (prinsip least privilege)
- [ ] Tidak ada secret yang di-hardcode di workflow

Bonus (opsional):

- [ ] Scan image dengan Trivy
- [ ] Matrix Python 3.11 dan 3.12 untuk job test
- [ ] Batalkan run lama dengan `concurrency`

## Di luar cakupan (tahap berikutnya)

Push image ke registry (CD) dan docker-compose belum dibahas di project ini.
