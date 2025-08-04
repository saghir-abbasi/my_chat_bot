FROM python:3.9-slim

ENV UV_CACHE_DISABLE=1

# Ensure writable directory for Chainlit
ENV CHAINLIT_DATA_DIR=/app/files
RUN mkdir -p /app/files

WORKDIR /app



RUN pip install --upgrade pip && pip install uv
COPY . .

RUN uv pip install --system --editable .

EXPOSE 7860 8001

CMD ["python", "src/chat_bot/main.py"]