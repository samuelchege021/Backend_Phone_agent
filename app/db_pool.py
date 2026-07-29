# db_pool.py
import os
from psycopg2 import pool
from dotenv import load_dotenv

load_dotenv()

connection_pool = pool.SimpleConnectionPool(
    1, 10,  # min 1, max 10 connections kept open and reused
    os.environ["SUPABASE_DATABASE_URL"]
)

def get_conn():
    return connection_pool.getconn()

def release_conn(conn):
    connection_pool.putconn(conn)