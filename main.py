from fastapi import FastAPI

app = FastAPI(

    title = "AI Due Diligence Copilot",
    description = "AI-powered company research and analysis platform",
    version = "0.1.0"

)

@app.get("/")
def home():
    return {
        "message":"Welcome to Ai Due Diligence Copilot",
        "Status":"Running"
    }

@app.get("/health")
def health_check():
    return {
        "Status":"Healthy"
    }