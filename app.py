# import flask
from flask import Flask, render_template, request
import redis
# import pyngrock
# from pyngrok import ngrok

# creating the app APIapp 
APIapp = Flask(__name__)

#Add connectio of Redis
r = redis.Redis(
    host='localhost',
    port=6379,
    decode_responses=True
)

#Routing Url Binding for main function
@APIapp.route("/")
def main():
    # return "<h1>main page</h1>"
    return render_template('home.html')

# 1st get_hello call 
@APIapp.route("/get_hello", methods=["GET"])
def get_hello():
    return "Hello World!"

# 2nd add_number call 
@APIapp.route("/add_number", methods=["GET"])
def add_number():
    num1 = int(request.args.get("num1", 0))
    num2 = int(request.args.get("num2", 0))
    return str(num1 + num2)
    
# http://localhost:6020/add_number?num1=10&num2=20
# https://ailene-uncursed-overjealously.ngrok-free.dev/add_number?num1=10&num2=20


@APIapp.route("/sent_message", methods=["GET"])
def sent_message():
    msg = request.args.get("msg")
    # storing data in redis
    r.set("message", msg) #key value set
    # return the data using redis
    return r.get("message") #display the key's value

# http://localhost:6020/sent_message?msg=HelloRedis
# https://ailene-uncursed-overjealously.ngrok-free.dev/sent_message?msg=Hello


if __name__ == "__main__":
    # i change the ip and i use my own ip # APIapp.run(host='0.0.0.0') #defult root url
    APIapp.run(debug=True, host='0.0.0.0', port=6020)
