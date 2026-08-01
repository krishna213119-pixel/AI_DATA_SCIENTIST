from fastapi import FastAPI

from api.routes import router


app = FastAPI(
    title="AI Data Scientist Agent API",
    description=(
        "An autonomous AI system "
        "for dataset analysis and "
        "machine learning."
    ),
    version="1.0.0"
)


app.include_router(
    router
)


@app.get("/")
def home():

    return {
        "message": (
            "AI Data Scientist Agent "
            "API is running"
        )
    }