# Databricks notebook source
import os
import pandas as pd
from logger import logger

from youtube_client import get_youtube_service
from config import CHANNEL_ID,OUTPUT_FOLDER
from utils import execute_with_retry


def extract_playlists(youtube):

    try:

        logger.info("Starting Playlist Extraction")

        youtube = get_youtube_service()

        logger.info(f"Fetching playlists for Channel ID: {CHANNEL_ID}")

        response =execute_with_retry( youtube.playlists().list(

            part="snippet,contentDetails",

            channelId=CHANNEL_ID,

            maxResults=50

        ).execute)

        logger.info("Playlist data received successfully.")

        data = []

        for item in response["items"]:

            data.append({

                "playlist_id": item["id"],

                "title": item["snippet"]["title"],

                "description": item["snippet"]["description"],

                "published_at": item["snippet"]["publishedAt"],

                "video_count": item["contentDetails"]["itemCount"]

            })

        logger.info(f"Total Playlists Extracted: {len(data)}")

        df = pd.DataFrame(data)

        df.to_csv(os.path.join(OUTPUT_FOLDER,"playlists.csv"),

            

            index=False

        )

        logger.info("playlists.csv saved successfully.")

        print(df)

        logger.info("Playlist Extraction Completed Successfully.")

        return df

    except Exception as e:

        logger.exception(f"Playlist Extraction Failed: {e}")

        raise