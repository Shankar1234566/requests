from fastapi import FastAPI
import requests

app = FastAPI(title="Requests API")

@app.get("/")
def root():
    return {"service": "requests", "status": "live"}

@app.get("/test/")
def test_http():
    r = requests.get("https://httpbin.org/get", timeout=10)
    return {"status_code": r.status_code, "origin": r.json().get("origin"), "url": r.url}
