import os
import time
from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
APP_NAME=os.getenv("APP_NAME","devops-lab-api")
APP_ENV=os.getenv("APP_ENV","development")
APP_VERSION=os.getenv("APP_VERSION","1.0.0")
app=FastAPI(title="DevOps Deployment & Automation Lab",version=APP_VERSION)
REQUESTS=Counter("devops_lab_http_requests_total","Total HTTP requests",["method","endpoint","status"])
LATENCY=Histogram("devops_lab_request_duration_seconds","Request duration in seconds",["endpoint"])
@app.middleware("http")
async def observe(request,call_next):
    start=time.time(); response=await call_next(request); endpoint=request.url.path
    REQUESTS.labels(request.method,endpoint,response.status_code).inc(); LATENCY.labels(endpoint).observe(time.time()-start); return response
@app.get("/")
def root(): return {"service":APP_NAME,"environment":APP_ENV,"version":APP_VERSION,"message":"DevOps lab is running"}
@app.get("/health/live")
def live(): return {"status":"alive"}
@app.get("/health/ready")
def ready(): return {"status":"ready","environment":APP_ENV}
@app.get("/config")
def config(): return {"app_name":APP_NAME,"app_env":APP_ENV,"app_version":APP_VERSION,"secret_configured":bool(os.getenv("DEMO_API_KEY"))}
@app.get("/metrics")
def metrics(): return Response(generate_latest(),media_type=CONTENT_TYPE_LATEST)
