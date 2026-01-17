from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import random
import os

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

USERS_EXCEL_FILE = "./DB/users.xlsx"

class User(BaseModel):
    firstName: str | None = None
    lastName: str | None = None
    email: str | None = None
    contactNo: str | None = None
    permanentAddress: str | None = None
    temporaryAddress: str | None = None
    gender: str | None = None
    qualification: str | None = None
    company: str | None = None
    role: str | None = None
    username: str
    password: str
    confirmPassword: str | None = None
@app.post("/register")
def register(user: User):
    # Validation: password match
    if user.password != user.confirmPassword:
        raise HTTPException(status_code=400, detail="Passwords do not match")

    # Convert to dict and drop confirmPassword
    user_data = user.dict()
    del user_data["confirmPassword"]

    # If Excel exists, append; else create new
    if os.path.exists(USERS_EXCEL_FILE):
        df = pd.read_excel(USERS_EXCEL_FILE)
        # Check if username already exists
        if user.username in df["username"].values:
            # Generate suggestions
            base1 = f"{user.firstName}{user.lastName}"
            base2 = f"{user.firstName}{user.lastName[:1]}"
            suggestions = [
                base1,
                f"{base1}{random.randint(1,99)}",
                f"{user.firstName}{random.randint(1,99)}{user.lastName}",
                base2,
                f"{base2}{random.randint(1,99)}",
            ]
            raise HTTPException(
                status_code=400,
                detail={"error": "User already exists", "suggestions": suggestions}
            )
        next_user_id = int(df["UserID"].max()) + 1 if "UserID" in df.columns else 1
        user_data["UserID"] = next_user_id
        df = pd.concat([df, pd.DataFrame([user_data])], ignore_index=True)
    else:
        user_data["UserID"] = 1
        df = pd.DataFrame([user_data])

    df.to_excel(USERS_EXCEL_FILE, index=False)
    return {"message": f"Registered successfully with UserID {user_data['UserID']}"}

@app.post("/login")
def login(user: User):
    if not os.path.exists(USERS_EXCEL_FILE):
        raise HTTPException(status_code=404, detail="No users registered yet")

    df = pd.read_excel(USERS_EXCEL_FILE)

    # Normalize column names
    df.columns = df.columns.str.strip().str.lower()

    # Normalize values
    df["username"] = df["username"].astype(str).str.strip().str.lower()
    df["password"] = df["password"].astype(str).str.strip()

    input_username = user.username.strip().lower()
    input_password = user.password.strip()

    match = df[(df["username"] == input_username) & (df["password"] == input_password)]
    if not match.empty:
        user_id = int(match["userid"].values[0]) if "userid" in df.columns else None
        return {"message": "Login successful", "userId": user_id}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

