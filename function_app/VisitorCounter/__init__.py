from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple in-memory counter
counter_file = "/app/counter.txt"

def get_count():
    try:
        with open(counter_file, "r") as f:
            return int(f.read().strip())
    except:
        return 0

def save_count(value):
    with open(counter_file, "w") as f:
        f.write(str(value))

@app.get("/visitors")
def visitors():
    count = get_count()
    count += 1
    save_count(count)
    return {"visits": count}
