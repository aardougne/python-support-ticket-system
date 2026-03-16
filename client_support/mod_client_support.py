import socket
import getpass
import requests

# URL of the support service
url = 'http://localhost:5500/v1/qsupport/support'

print('=== IT Support Request ===')

employee_name = input('Nom de l\'employé: ')
birth_date = input('Date de naissance (YYYY-MM-DD): ')
issue_type = input('Type de problème (ex: Printer, VPN, Email): ')
description = input('Description du problème: ')

# Obtenir nom de la machine et utilisateur OS
machine_name = socket.gethostname()
os_user = getpass.getuser()

demande = {
    'employee_name': employee_name,
    'birth_date': birth_date,
    'issue_type': issue_type,
    'description': description,
    'machine_name': machine_name,
    'os_user': os_user
}

reponse = requests.post(url, json=demande)

data = reponse.json()
print(f"Demande envoyée avec succès. Statut: {data['status']}")
