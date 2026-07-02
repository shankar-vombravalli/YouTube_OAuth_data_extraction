# Databricks notebook source
import os
import pandas as pd
from logger import logger
from utils import execute_with_retry
from config import CHANNEL_ID,OUTPUT_FOLDER


def extract_channel(youtube):

    try:

        logger.info("Starting Channel Extraction")


        logger.info(f"Fetching channel data for Channel ID: {CHANNEL_ID}")

        response = execute_with_retry(youtube.channels().list(

            part="snippet,statistics,contentDetails",

            id=CHANNEL_ID

        ).execute)

        logger.info("Channel data received successfully.")

        data = []

        for item in response["items"]:

            data.append({

                "channel_id": item["id"],

                "title": item["snippet"]["title"],

                "description": item["snippet"]["description"],

                "published_at": item["snippet"]["publishedAt"],

                "country": item["snippet"].get("country"),

                "subscribers": item["statistics"].get("subscriberCount"),

                "views": item["statistics"].get("viewCount"),

                "videos": item["statistics"].get("videoCount"),

                "uploads_playlist":
                    item["contentDetails"]["relatedPlaylists"]["uploads"]

            })

        logger.info(f"Total Channels Extracted: {len(data)}")

        df = pd.DataFrame(data)

        df.to_csv(os.path.join(OUTPUT_FOLDER,"channels.csv"),
    

            index=False

        )

        logger.info("channels.csv saved successfully.")

        print(df)

        logger.info("Channel Extraction Completed Successfully.")

        return df

    except Exception as e:

        logger.exception(f"Channel Extraction Failed: {e}")

        raise