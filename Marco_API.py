from fastapi import FastAPI, Header, Body, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, List
import random 



class Item(BaseModel):
    item_name: Optional[str] = Field(None, alias="item-name", serialization_alias="item-name")
    quantity: Optional[int] = None
    price: Optional[float] = None

class PostCart(BaseModel):
    cart_id: Optional[int] = Field(None, alias="cart-id", serialization_alias="cart-id")
    item_name: Optional[str] = Field(None, alias="item-name", serialization_alias="item-name")
    quantity: Optional[int] = None
    price: Optional[float] = None

class deleteCart(BaseModel):
    cart_id: Optional[int] = Field(None, alias="cart-id", serialization_alias="cart-id")



    
class InternalItem(BaseModel):
    item_name: str
    quantity: int
    price: float

class InternalCart(BaseModel):
    cart_id: int
    items: List[InternalItem]

carts = [ InternalCart(cart_id = 12, items=[
    InternalItem(item_name="beer", quantity=5, price=10.99)
]), 
        InternalCart(cart_id = 23, items=[
            InternalItem(item_name="wine", quantity=8, price=20.99)
        ])
]

key = "this-is-the-api-key"
    

app = FastAPI()



@app.get("/health")
def health():
    return {"Status":"Health Ok"}

@app.get("/cart")
def get_cart(cart_id: Optional[int] = Query(None, alias='cart-id'),
             api_key: Optional[str] = Header(None)):
    if api_key is None: #check for api key
        return JSONResponse(status_code=403, content={"status":"failure"})
    #check for params
    if cart_id is None:
        return JSONResponse(status_code=400, content={"status":"failure"})
    #find cart if cart not in database return failure.
    for cart in carts:
        if cart.cart_id == cart_id:
            return {"status":"success", cart.cart_id:cart.model_dump(exclude='cart_id', by_alias=True)}
    return JSONResponse(status_code=400, content={"status":"failure"})

@app.post("/cart") #body must be a list of items
def post_cart(body: PostCart = Body(...), api_key: Optional[str] = Header(None)):
    if api_key is None: #check for api key
        return JSONResponse(status_code=403, content={"status":"failure"})
    
    incoming_item = InternalItem(item_name=body.item_name, quantity=body.quantity, price=body.price)
    cart_id = body.cart_id

    if not incoming_item:
        return JSONResponse(status_code=400, content={"status": "failure", "message": "No items provided"})
    
    if incoming_item.item_name is None or incoming_item.quantity is None or incoming_item.price is None:
        return JSONResponse(status_code=400, content={"status": "failure", "message": "Missing required field(s) in item"})

    #if cart id not privided make one
    if cart_id is None:
        new_cart_id = random.randint(1, 100)
        new_cart = InternalCart(cart_id=new_cart_id, items=[incoming_item])
        carts.append(new_cart)
        return JSONResponse(status_code=200, content={"cart-id": new_cart_id, "status": "success"})
    
    #if cart id is provided just add the item to the cart
    for cart in carts:
            if cart.cart_id == cart_id:
                #check if item is already in the cart if so just add the incoming quantity
                for item in cart.items:
                    if item.item_name == incoming_item.item_name:
                        item.quantity += incoming_item.quantity
                        return JSONResponse(status_code=200, content={"cart-id":cart_id, "status":"sucess"})
                cart.items.append(incoming_item)
                return JSONResponse(status_code=200, content={"cart-id":cart_id, "status":"sucess"})
            return JSONResponse(status_code=200, content={"cart-id":cart_id, "status":"sucess"})
    #if cart id is not found return fail
    return JSONResponse(status_code=400, content={"status":"failure", "message":"cart-id not found"})

@app.delete("/cart")
def delete_cart(body: deleteCart = Body(alias='cart-id'),  api_key: Optional[str] = Header(None)):
    if api_key is None: #check for api key
        return JSONResponse(status_code=403, content={"status":"failure"})
    for cart in carts:
        print(cart.cart_id)
        if cart.cart_id == body.cart_id:
            carts.remove(cart)
            return JSONResponse(status_code=200, content={"status":"success"})
    return JSONResponse(status_code=400, content={"status":"failure"})

                

