from fastapi import FastAPI
import platform # Server ရဲ့ အချက်အလက်တချို့ကို ယူကြည့်ဖို့

# App ကို စတင်ခြင်း
app = FastAPI()

# 1. ပင်မ Endpoint (/)
@app.get("/")
def read_root():
    return {"message": "Hello from Render!",
            "status": "This service is running perfectly without a database."}

# 2. Server အကြောင်းပြတဲ့ Endpoint
@app.get("/info")
def get_system_info():
    # ဒီ Endpoint က Server ရဲ့ Python version နဲ့ OS ကို ပြန်ပေးပါမယ်
    # ဒါက Database မလိုဘဲ အလုပ်လုပ်နိုင်တယ်ဆိုတာ ပြတာပါ
    return {
        "running_system": platform.system(),
        "python_version": platform.python_version()
    }

# 3. Input (Query Parameter) လက်ခံတဲ့ Endpoint
@app.get("/greet")
def greet_user(name: str = "Guest"):
    # URL မှာ ?name=John လို့ထည့်ခေါ်ရင် John ကိုနှုတ်ဆက်မယ်
    # ဘာမှမထည့်ရင် Guest ကိုနှုတ်ဆက်မယ်
    return {"greeting": f"Hi {name}, welcome!"}