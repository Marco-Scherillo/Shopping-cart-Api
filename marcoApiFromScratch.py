import fastapi

app = fastapi.FastAPI()
users = []

@app.get("/health")
def health():
    return {"Status":"Health Ok"}

#install bruno...

@app.post("/users")
def create_user(body = fastapi.body()):
        users.append(body["username"])
        return {"status" : "user added"}