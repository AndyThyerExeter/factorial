import os
import requests
from flask import Flask, request

def factorial(num):
    if num == 1:
        return 1
    else:
        return num * factorial(num-1)
    
app = Flask(__name__)

@app.route("/factorial",methods=["POST"])
def endpoint():
    js = request.get_json()
    num = js.get("argument")
    if type(num) == int:
        return {"result": factorial(num)}, 200 
    else:
        return {}, 400
    
if __name__ == "__main__":
  app.run(host="localhost",port=3000)