from fastapi import FastAPI

from app.domain.dice import roll_dice

app = FastAPI(title="Py Rogue")

@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/roll_dice")
def roll_dice_endpoint():
    value = roll_dice(6)
    return {"value": value}