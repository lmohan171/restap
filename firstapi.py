from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

#@ is a decorator or which gives power
#import uvicorn, pip install uvicorn


@app.get("/lalit/m")
         
def add(a:int,b:int):
    return a+b
print(add(3,4))


class subtractmodel(BaseModel):
    a:int
    b:int

def sub(a:int,b:int):
    return a-b

@app.post("/sub/kumar")


def subtract_number(model:subtractmodel):
    return sub(model.a,model.b)


user_db={
    1:{"name":"lalit","age":24},
    2:{"name":"kumar","age":22},
    3:{"name":"rahul","age":40}
}

class User(BaseModel):
    name:str
    age:int

@app.put("/user/{user_id}")

def user_update(user_id:int, user:User):
    if user_id in user_db:
        user_db[user_id]=user.dict()
        print(user_db)
        return ("message", "user updated successfuly")
        
    else:
        return("message","User not found")



@app.delete("/user/kumar/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        print(user_db)
        return("message", "user deleted successfully")
    else:
        return("message","user not deleted")
print(user_db)



#command to run: uvicorn firstapi:app --reload
#to run the server, use the command in the terminal
#uvicorn firstapi:app --reload
#this will start the server and you can access it at http://127.0.0.1:8000
#else use python -m uvicorn firstapi:app --reload
#This command is used to force run uvicorn where ever the uvicorn library is stored.
##to access the API, go to http://127.0.0.1:8000/lalit/m
