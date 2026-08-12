# Kube AI Platform

A cloud-native AI platform built incrementally with Python, FastAPI, Docker, Kubernetes, CI/CD, and Google Cloud.

> 🚧 This project is under active development.

## Current Status

* [x] Initial FastAPI application
* [x] Health check endpoint
* [x] Swagger UI / OpenAPI documentation
* [ ] Docker
* [ ] Kubernetes
* [ ] CI/CD
* [ ] Helm
* [ ] GitOps with Argo CD
* [ ] Monitoring
* [ ] Infrastructure as Code with Terraform
* [ ] Google Cloud deployment

## Tech Stack

* Python
* FastAPI
* Uvicorn

More technologies will be added as the project evolves.

## Running Locally

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
uvicorn app.main:app --reload
```

API:

`http://127.0.0.1:8000`

Swagger UI:

`http://127.0.0.1:8000/docs`

Health check:

`http://127.0.0.1:8000/health`

