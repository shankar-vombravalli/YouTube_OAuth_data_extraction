# Databricks notebook source
import os
from dotenv import load_dotenv

load_dotenv()


SCOPES=[os.getenv("SCOPES")]
CLIENT_SECRET_FILE=os.getenv("CLIENT_SECRET_FILE")
TOKEN_FILE=os.getenv("TOKEN_FILE")
CHANNEL_ID=os.getenv("CHANNEL_ID")

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

MAX_RETRIES=3
RETRY_DELAY=2

OUTPUT_FOLDER="output"
LOG_FOLDER="logs"

API_SERVICE_NAME="youtube"
API_VERSION="v3"