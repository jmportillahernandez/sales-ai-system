# Sales AI System

Sistema inteligente de indicadores de ventas basado en metodología Friedman + IA.

## Funcionalidades
- Registro de ventas
- Cálculo de KPIs
- Resumen ejecutivo
- Análisis automático con IA
- Predicción simple de ventas

## Stack
- Python
- FastAPI
- MySQL
- SQLAlchemy
- OpenAI API
- Scikit-learn

## Ejecutar
```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload


Endpoints
POST /sales/
GET /sales/
GET /sales/summary
POST /ai/analysis
POST /ai/prediction



---


sql
CREATE DATABASE sales_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE sales_ai;

CREATE TABLE sales_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    seller_name VARCHAR(150) NOT NULL,
    branch_name VARCHAR(150) NOT NULL,
    sale_date DATE NOT NULL,
    tickets INT NOT NULL DEFAULT 0,
    units INT NOT NULL DEFAULT 0,
    revenue DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    conversion_rate DECIMAL(5,2) NULL,
    avg_ticket DECIMAL(12,2) NULL,
    items_per_ticket DECIMAL(8,2) NULL,
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

EJEMPLOS
CREAR VENTA

curl -X POST "http://127.0.0.1:8000/sales/" \
  -H "Content-Type: application/json" \
  -d '{
    "seller_name": "Miguel Portilla",
    "branch_name": "Sucursal Centro",
    "sale_date": "2026-03-19",
    "tickets": 25,
    "units": 40,
    "revenue": 18500,
    "conversion_rate": 32.5
  }'

  OBTENER RESUMEN
  curl "http://127.0.0.1:8000/sales/summary?seller_name=Miguel%20Portilla"

  OBTENER ANALISIS CON IA

  curl -X POST "http://127.0.0.1:8000/ai/analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "seller_name": "Miguel Portilla",
    "branch_name": "Sucursal Centro",
    "days": 30
  }'

  PREDICCION
  curl -X POST "http://127.0.0.1:8000/ai/prediction" \
  -H "Content-Type: application/json" \
  -d '{
    "seller_name": "Miguel Portilla",
    "branch_name": "Sucursal Centro",
    "days": 30
  }'

  