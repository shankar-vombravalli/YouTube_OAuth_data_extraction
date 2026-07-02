# Databricks notebook source
import os
from logger import logger

from google.oauth2.credentials import Credentials

from google_auth_oauthlib.flow import InstalledAppFlow

from google.auth.transport.requests import Request

from config import SCOPES
from config import CLIENT_SECRET_FILE
from config import TOKEN_FILE


def authenticate():
    logger.info("starting OAuth Authentication")

    creds = None

    if os.path.exists(TOKEN_FILE):
        logger.info("Existing token.json found. Loading credentials.")

        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE,
            SCOPES
        )

    if not creds or not creds.valid:
        logger.info("credential are invalid or missing")

        if creds and creds.expired and creds.refresh_token:
            logger.info("Access Token expired. Refreshinh Access Token.")

            creds.refresh(Request())
            logger.info("Access Token refreshed successfully")

        else:
            logger.info("Opening browser for Google OAuth login.")

            flow = InstalledAppFlow.from_client_secrets_file(
                CLIENT_SECRET_FILE,
                SCOPES
            )

            creds = flow.run_local_server(port=0)
            logger.info("User authentication completed successfully.")

        os.makedirs("token", exist_ok=True)

        with open(TOKEN_FILE, "w") as token:

            token.write(creds.to_json())
        logger.info("token.json saved successfully")
        
    else:
        logger.info("Existing credential are valid")
    logger.info("OAuth Authentication Completed")

    return creds