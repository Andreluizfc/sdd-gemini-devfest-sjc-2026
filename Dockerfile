# Dockerfile didático para o backend FastAPI
FROM python:3.12-slim

# Evita que o Python gere arquivos .pyc e permite logs em tempo real (unbuffered)
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /code

# Instalando dependências primeiro para aproveitar o cache de camadas do Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código da aplicação para dentro do container
COPY ./app ./app

# Comando para iniciar a aplicação com reload automático para desenvolvimento
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
