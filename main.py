from fastapi import FastAPI

app = FastAPI(title="System Management Platform")


@app.get("/")
def root():
    return {"message": "System Management Platform is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}