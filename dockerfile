FROM python:3.10-slim

WORKDIR /app

# මුලින්ම requirements install කරමු (Caching සඳහා හොඳයි)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ඉන්පසු සියලුම කේතයන් (main.py ඇතුළුව) කොපි කරමු
COPY . .

# 👈 මෙන්න මේ පේළිය හරියටම මෙහෙම තියෙන්න ඕනේ:
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]