from fastapi import FastAPI, Request
from mockData import products

app = FastAPI()

#path params
@app.get("/product/{product_id}")
def get_one_product(product_id:int):

    for oneProduct in products:
        if oneProduct.get("id")== product_id:
            return oneProduct
    return{
        "error":"Product not found in this ID"
    }


#query params

@app.get('/greet')
def greet_user(request:Request):
    query_params = dict(request.query_params)
    
    return{
        "greet":f"Hello {query_params.get("name")} How are you? and your age is {query_params.get("age")}"
    }