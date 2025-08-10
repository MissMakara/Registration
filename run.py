from flask import Flask

from app.routes.home import hello
from app.routes.client import receive_xml

app=Flask(__name__)


app.add_url_rule("/", view_func=hello)

app.add_url_rule("/register", view_func=receive_xml, methods=['POST'])


if __name__=="__main__":
    app.run(port=5000, debug=True)
