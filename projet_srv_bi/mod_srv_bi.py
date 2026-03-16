import requests
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/v1/bi/support', methods=['GET'])
def analyser_data():
    # appel select de la dao
    url = 'http://localhost:5600/v1/dao/support'
    reponse = requests.get(url)
    data = reponse.json()

    # return data vers le client BI
    return jsonify({'data': data})

if __name__ == '__main__':
    app.run(debug=True, port=5400)
