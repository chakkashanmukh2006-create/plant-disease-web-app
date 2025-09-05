from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from model import load_model, predict_disease
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = load_model()


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    diagnosis, confidence, remedy = predict_disease(model, image_bytes)
    return {
        "diagnosis": diagnosis,
        "confidence": confidence,
        "remedy": remedy
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
