# SocialChain — Options Tech

Automação de postagens com LangChain, FastAPI e ChatGPT. Gera tópicos, cria textos e imagens, valida com QA, agenda/publica e coleta analytics.

## Stack
- Python 3.11+
- FastAPI
- LangChain + OpenAI
- PostgreSQL (SQLite para testes)
- APScheduler (ou Celery+Redis)
- Cloudinary/S3
- Docker + Docker Compose

## Rodando
1. Copie `.env.example` para `.env` e preencha as chaves.
2. Suba a stack:
```bash
docker compose up --build
```
3. API em `http://localhost:8000` (docs em `/docs`).

## Estrutura
```
social-agents/
  apps/
    api/
    workers/
  agents/
  core/
    clients/
  data/
    migrations/
  tests/
  docker-compose.yml
  Dockerfile
  pyproject.toml
  README.md
```

## Critérios de Aceite
- Gera 1 post completo (texto + imagem) por rede social a partir de um tópico
- Agendamento e publicação automáticos
- Analytics coletado e armazenado
- Logs e retries configurados

## Desenvolvimento
- Modo dev: `docker compose up` com reload
- Banco: `postgres://postgres:postgres@db:5432/socialchain`
- Migrações podem ser adicionadas com Alembic futuramente

## Segurança
- Use variáveis de ambiente para segredos
- Revise permissões de OAuth nas redes sociais
