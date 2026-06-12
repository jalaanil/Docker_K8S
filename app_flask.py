from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    # Reads 'name' from query string, defaults to 'World'
    name = request.args.get('name', 'World')
    return f"<h1>Hello ... from flask ..., {name}!</h1> "

@app.route('/secrets')
def secrets():
    # Reads 'name' from query string, defaults to 'World'
    s1 = open("/api_secrets/api-secret1").read()
    s2 = open("/api_secrets/api-secret2").read()
    return f"<h1>Hello ... from flask .. s1 is {s1} and s2 i {s2}!</h1>"    

@app.route('/configs')
def configs():

    props = {}
    with open('/config_dir/app.properties') as f:
        for line in f:
            key, value = line.strip().split('=')
            props[key] = value

    return f"<h1>properties are {props}</h1>"  

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)