from fastapi import FastAPI
import json
import pandas as pd

app = FastAPI()


@app.get("/")
def hello():
    return {"msg": "Patient Management System API"}

@app.get("/about")
def about():
    return {"msg" : "A fully functional API to manage your patient records"} 


@app.get("/view")
def view():
     df = pd.read_csv("students_complete.csv")
     return {
            "columns": list(df.columns),
            "total_rows": len(df),
            "data": df.fillna("").to_dict(orient="records")
     }


