from flask import Flask

server=Flask(__name__)

@server.get('/')
def homepage():
    return "THIS IS HOMEPAGE..."

@server.get('/welcome')
def welcome():
    return "WELCOME TO DEVIL'S WORLD..."

server.run()