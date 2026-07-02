# Databricks notebook source
from googleapiclient.discovery import build

from auth import authenticate
from logger import logger


def get_youtube_service():

    try:

        logger.info("Creating YouTube API Service")

        credentials = authenticate()

        youtube = build(
            "youtube",
            "v3",
            credentials=credentials
        )

        logger.info("YouTube API Service Created Successfully")

        return youtube

    except Exception as e:

        logger.exception(f"Failed to Create YouTube API Service: {e}")

        raise