from flask import Flask
server= Flask(__name__)
@server.get('/')
def homepage():
    return "<html><body><h1>THIS IS HOMEPAGE</h1></body></html>"
@server.get('/w')
def w():
    return "<html><body><h1>WELCOME TO THE DKTE</h1></body></html>"
server.run(host='0.0.0.0',port=4000)