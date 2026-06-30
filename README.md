# AI GOLD ANALYZER PRO

Proyek monorepo: Android client (Kotlin + Jetpack Compose), Backend FastAPI, AI Engine (XGBoost/LightGBM/RandomForest), MT5 realtime connector, Telegram bot, PostgreSQL, Dockerize.

Struktur:
- android/ -> Android Studio project (Compose)
- backend/ -> FastAPI app, DB, ML API
- ml/ -> training scripts, model artifacts
- docker-compose.yml -> menjalankan backend, db, telegram bot, mt5 connector

Cara cepat menjalankan (developer):
1. Copy .env.example ke backend/.env dan isi variabel (POSTGRES_PASSWORD, TELEGRAM_TOKEN, JWT_SECRET, MT5 creds).
2. Jalankan: docker compose up --build
3. Backend tersedia di http://localhost:8000
4. Buka Android Studio, import project di android/ dan jalankan emulator atau device.

Catatan:
- MT5 connector membutuhkan instalasi MetaTrader5 Python package and koneksi ke terminal. Saat ini ada file placeholder.
- Models akan disimpan di ml/models/ sebagai joblib pickle.
