FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y python3 python3-pip python3-venv openssh-client && apt-get clean && rm -rf /var/lib/apt/lists/*
RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY ./tests ./tests
CMD ["pytest", "-v"]