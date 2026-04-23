from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    version = os.getenv('APP_VERSION', '1.0.0')
    return f"Hello! App Version: {version}. DevOps is awesome!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
