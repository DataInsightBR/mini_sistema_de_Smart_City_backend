# 🚀 SmartCity API

API REST para gerenciamento e monitoramento de problemas urbanos, desenvolvida com **FastAPI** e **SQLite**.

## 📌 Objetivo

Permitir o cadastro, consulta e gerenciamento de ocorrências urbanas, como:

* 🕳️ Buracos em vias públicas
* 💡 Iluminação pública danificada
* 🗑️ Lixo acumulado
* 🚧 Vazamentos de esgoto

A API pode ser integrada a:

* Dashboard Streamlit
* Aplicações React/Vue
* OpenStreetMap + Leaflet
* Aplicativos Mobile

---

# 🏗️ Tecnologias

* Python 3.12+
* FastAPI
* SQLite
* Uvicorn
* Pydantic

---

# 📂 Estrutura do Projeto

```text
backend-api/

├── app/
│   ├── routers/
│   │   └── problems.py
│   │
│   ├── schemas.py
│   ├── database.db
│   └── main.py
│
├── requirements.txt
├── render.yaml
└── README.md
```

---

# ⚙️ Instalação

## Clonar repositório

```bash
git clone https://github.com/seu-usuario/smartcity-api.git

cd smartcity-api
```

## Criar ambiente virtual

Windows

```bash
python -m venv venv
```

Ativar

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Instalar dependências

```bash
pip install -r requirements.txt
```

---

# ▶️ Executar API

Entre na pasta app:

```bash
cd app
```

Inicie o servidor:

```bash
python -m uvicorn main:app --reload
```

---

# 📚 Documentação Swagger

Após iniciar a aplicação:

Swagger UI

```text
http://127.0.0.1:8000/docs
```

Redoc

```text
http://127.0.0.1:8000/redoc
```

---

# 🗄️ Banco de Dados

Tabela principal:

```sql
CREATE TABLE urban_problems (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    description TEXT,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    status TEXT DEFAULT 'aberto',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

# 🔌 Endpoints

## Listar ocorrências

```http
GET /api/problems/
```

---

## Buscar ocorrência por ID

```http
GET /api/problems/{id}
```

---

## Criar ocorrência

```http
POST /api/problems/
```

Exemplo:

```json
{
  "category": "buraco",
  "description": "Buraco próximo ao mercado",
  "latitude": -22.12,
  "longitude": -51.39
}
```

---

## Excluir ocorrência

```http
DELETE /api/problems/{id}
```

---

# 🌎 Integração com Leaflet

Exemplo de consumo da API:

```javascript
const response = await fetch(
  "http://localhost:8000/api/problems/"
);

const data = await response.json();

data.forEach(item => {

  L.marker([
    item.latitude,
    item.longitude
  ])
  .addTo(map)
  .bindPopup(item.description);

});
```

---

# ☁️ Deploy

## Render

A aplicação já possui suporte para deploy via:

```text
render.yaml
```

Após conectar o repositório ao Render, o deploy será realizado automaticamente.

---

# 👨‍💻 Autor

David de Souza Alves

Projeto desenvolvido para estudos, portfólio e aplicações de cidades inteligentes (Smart Cities).

---

# 📄 Licença

Este projeto está licenciado sob a Licença MIT.

Copyright (c) 2026 David de Souza Alves

```
```
