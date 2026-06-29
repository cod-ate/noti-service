from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():

    return {
        "service": "Notification Service",
        "status": "Running"
    }


@app.get("/health")
def health():

    return {
        "status": "Healthy"
    }