# ML Recomendação de Bandas

Aplicação full stack que usa Machine Learning para recomendar bandas de Rock e Metal com base na banda informada pelo usuário.

## Tecnologias

- **Back-end:** Python, FastAPI, Uvicorn, Pydantic, Scikit-Learn, Joblib e Pandas
- **Front-end:** React, Vite, JavaScript e CSS3

## Como rodar

**Back-end:**
```bash
pip install fastapi uvicorn pydantic scikit-learn joblib pandas
uvicorn api:app --reload
Front-end:

Bash
cd frontend
npm install
npm run dev
Endpoint
POST /recomendar

Entrada (JSON): { "nome_banda": "Metallica" }

Resposta: { "recomendacoes": [{ "nome_banda": "Megadeth", "subgenero": "Thrash Metal", "decada": 1980 }] }

Autor
Guilherme Alves Zampar — GitHub
