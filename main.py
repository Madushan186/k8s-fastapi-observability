from fastapi import FastAPI
import time
# 1. Prometheus සඳහා අවශ්‍ය ලිබ්‍රරි එක Import කරන්න
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()

# 2. මෙය අනිවාර්යයෙන්ම අවශ්‍යයි! 
# මෙයින් තමයි පද්ධතියේ CPU/RAM දත්ත එකතු කරලා /metrics කියන පාර හදන්නේ.
Instrumentator().instrument(app).expose(app)

@app.get("/")
def read_root():
    return {"status": "ok", "message": "System is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/stress")
def stress_test():
    start_time = time.time()
    # CPU එකට ලොකු බරක් ලබා දෙන loop එක
    while time.time() - start_time < 30:
        _ = [i**2 for i in range(1000)] # මම මේක ටිකක් ශක්තිමත් කළා CPU එක ඉක්මනින් රත් වෙන්න
    return {"message": "Stress test finished"}