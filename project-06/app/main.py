from flask import Flask, jsonify, request

from app.config import Config


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def index():
        return jsonify(app=Config.APP_NAME, message="Halo dari container!")

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/api/greet")
    def greet():
        name = request.args.get("name", "dunia")
        return jsonify(message=f"Halo, {name}!")

    @app.get("/api/secret-check")
    def secret_check():
        # Hanya melaporkan APAKAH secret terbaca, tidak pernah menampilkan isinya.
        return jsonify(
            api_key_loaded=bool(Config.API_KEY),
            db_password_loaded=bool(Config.DB_PASSWORD),
        )

    return app


app = create_app()

if __name__ == "__main__":
    # Hanya untuk development lokal. Di container pakai gunicorn.
    app.run(host="0.0.0.0", port=Config.PORT)
