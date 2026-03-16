import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

def determiner_status_initial(issue_type: str) -> str:
    return 'OPEN'


@app.route('/v1/qsupport/support', methods=['POST'])
def creer_demande_support():
    data = request.get_json()

    employee_name = data['employee_name']
    birth_date = data['birth_date']
    issue_type = data['issue_type']
    description = data['description']
    machine_name = data['machine_name']
    os_user = data['os_user']

    status = determiner_status_initial(issue_type)

    # Payload EXACTLY matches what DAO expects
    payload = {
        'employee_name': employee_name,
        'birth_date': birth_date,
        'issue_type': issue_type,
        'description': description,
        'machine_name': machine_name,
        'os_user': os_user,
        'status': status
    }

    url_dao = 'http://localhost:5600/v1/dao/support'
    reponse = requests.post(url_dao, json=payload)

    # Keep it simple, but still handle DAO failure cleanly
    if reponse.status_code not in (200, 201):
        return jsonify({'message': 'error', 'dao_status': reponse.status_code}), 500

    return jsonify({'message': 'success', 'status': status}), 200


if __name__ == '__main__':
    app.run(debug=True, port=5500)
