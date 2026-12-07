from fastapi import FastAPI

app = FastAPI()
HOST = "0.0.0.0"  # Bandit's B104 rule detects hardcoded bindings to all network interfaces.


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/calculate")
def calculate(a: int, b: int):
    return {"result": a + b}