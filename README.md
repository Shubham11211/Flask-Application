# Flask application looks like this

first i create the app.py file

```
fromflaskimport Flask
app = Flask(__name__)
@app.route("/")
defhello_world():
    return "<p>Hello, World!</p>"
```

# Simple Setup Environemnt variables setup

I create the venv for vistual env

For Windows:

python -m venv venv
venv\Scripts\activate

## Quick Start Appliction

python app.py

## Step 4. [Optional] Install Redis

This step is only required if your service needs `Redis`

```
pip install redis
```

# import flask

from flask import Flask

# creating the app APIapp

APIapp =Flask(__name__)

#Routing Url Binding for main function

@APIapp.route("/")

defmain():

    return"main page"

# 1st get_hello call

@APIapp.route("/get_hello")

defget_hello():

    return"Hello get_hello"

# 2nd add_number call

@APIapp.route("/add_number")

defadd_number():

    return"Hello add_number"

# 3rd sent_msg using the redis

@APIapp.route("/sent_message")

defsent_message():

    return"Hello sent_message "

if__name__=="__main__":

    # i change the ip and i use my own ip

    # APIapp.run(host='0.0.0.0') #defult root url

    APIapp.run(host='0.0.0.0', port=6020)

# The Request Object[¶](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object "Link to this heading")

```
from flask import request
```

![1768493034589](image/README/1768493034589.png)

## Running the 3 Get method on the appliction

![1768477384042](image/README/1768477384042.png)

![1768477521679](image/README/1768477521679.png)

![1768477683782](image/README/1768477683782.png)

# Docker for Windows run command:

docker run -p 6020:6020 flask-app

# ngrock 1st method

(venv) C:\Users\shubh\Downloads\ngrok-v3-stable-windows-amd64>ngrok config add-authtoken 38IdlxIeq00SizHOqrOV5B7e3aq_349teGEhyaQqJ4c8cTKVR

(venv)C:\Users\shubh\Downloads\ngrok-v3-stable-windows-amd64>ngrok http 6020

# ngrock 2st method

![1768540772736](image/README/1768540772736.png)

# progrm running using ngrock

## http://localhost:6020/add_number?num1=10&num2=20

https://ailene-uncursed-overjealously.ngrok-free.dev/add_number?num1=10&num2=20

# http://localhost:6020/sent_message?msg=HelloRedis

https://ailene-uncursed-overjealously.ngrok-free.dev/sent_message?msg=Hello

## use redit storing the data in key value

import redis

   @t.overload  # type: ignore[override]

    defget(self, key: K) -> V |None: ...

reffernce

https://redis.io/docs/latest/develop/clients/redis-py/?utm_source=chatgpt.com

# Postman test

![1768493547202](image/README/1768493547202.png)

![1768493661312](image/README/1768493661312.png)

![1768493801434](image/README/1768493801434.png)
