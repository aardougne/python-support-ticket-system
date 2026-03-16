# Connection sur BD
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

from modele.mod_classes import SupportRequest


def fermer_connection(conn):
    conn.close()


def creer_bd(cde_ddl: str):
    conn, curseur = get_connection()
    curseur.execute(cde_ddl)
    fermer_connection(conn)


def get_connection():
    conn = sqlite3.connect('grcbd.sdb')
    curseur = conn.cursor()
    return conn, curseur


@app.route('/v1/dao/support', methods=['GET'])
def selectionner_data():
    conn, curseur = get_connection()
    requete = '''
        select id,
               employee_name,
               birth_date,
               issue_type,
               description,
               machine_name,
               os_user,
               status
        from support_requests
    '''
    curseur.execute(requete)

    registre = []
    for rec in curseur:
        registre.append(
            vars(
                SupportRequest(rec[0], rec[1], rec[2], rec[3],rec[4], rec[5], rec[6], rec[7]
                )
            )
        )

    fermer_connection(conn)
    return jsonify({'data': registre})


@app.route('/v1/dao/support', methods=['POST'])
def inserer_data():
    data = request.get_json()

    cde = '''
        insert into support_requests
        (employee_name, birth_date, issue_type, description,
         machine_name, os_user, status)
        values (?, ?, ?, ?, ?, ?, ?)
    '''

    conn, curseur = get_connection()
    curseur.execute(cde, [
        data['employee_name'],
        data['birth_date'],
        data['issue_type'],
        data['description'],
        data['machine_name'],
        data['os_user'],
        data['status']
    ])
    conn.commit()
    fermer_connection(conn)

    return jsonify({'message': 'success'}), 201


if __name__ == '__main__':
    cde_ddl = '''
        create table if not exists support_requests (
            id integer primary key autoincrement,
            employee_name text,
            birth_date text,
            issue_type text,
            description text,
            machine_name text,
            os_user text,
            status text,
            request_timestamp datetime default current_timestamp
        )
    '''
    creer_bd(cde_ddl)
    app.run(debug=True, port=5600)
