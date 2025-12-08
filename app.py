from flask import Flask
from fastapi import FastAPI
app = Flask(__name__)
print("FastAPI version:", FastAPI.__version__)

@app.route('/')
def home():
    return "<h1>Welcome to the Home Page!</h1>"

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=5000)


    
