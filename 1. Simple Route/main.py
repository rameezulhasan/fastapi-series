from fastapi import FastAPI, Request
from mockData import products

app = FastAPI()

@app.get('/home')
def home():
    return "Welcome to home page"

@app.get("/products")
def get_products():
    return products

