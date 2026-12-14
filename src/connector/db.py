import mysql.connector
from config import DB_CONFIG

def connect_to_database():
    return mysql.connector.connect(**DB_CONFIG)