TP de session pour le cours B11
Nom : Elie Adem

Description :
Application de gestion de demandes de support IT.
Un client capture une demande et l’envoie à un service.
Le service applique un statut et stocke la demande dans une BD SQLite.
Un client BI permet de consulter les demandes enregistrées.

Ordre d’exécution :
1. projet_service_dao/mod_main.py        (port 5600)
2. srv_support/mod_srv_support.py        (port 5500)
3. projet_srv_bi/mod_srv_bi.py           (port 5400)
4. client_support/mod_client_support.py
5. projet_client_bi/mod_client_bi.py

