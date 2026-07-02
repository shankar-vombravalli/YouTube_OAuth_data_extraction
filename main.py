# Databricks notebook source
import os

from logger import logger

from youtube_client import get_youtube_service

from extract_channels import extract_channel
from extract_playlists import extract_playlists
from extract_videos import extract_videos

# Database
from database.create_tables import create_tables
from database.insert_channel import insert_channel
from database.insert_playlist import insert_playlist
from database.insert_videos import insert_videos


def main():

    try:

        logger.info("=" * 60)
        logger.info("YouTube Data Pipeline Started")

        # Create output folder if it doesn't exist
        os.makedirs("output", exist_ok=True)

        logger.info("Output folder verified.")

        # Create YouTube API Service (OAuth Authentication)
        youtube = get_youtube_service()

        logger.info("YouTube API Service Ready")

        # Create Database Tables
        create_tables()

        logger.info("Database Tables Ready")

        # -----------------------------
        # Extract Channel Information
        # -----------------------------
        channel_df = extract_channel(youtube)

        # -----------------------------
        # Extract Playlist Information
        # -----------------------------
        playlist_df = extract_playlists(youtube)

        # -----------------------------
        # Get Upload Playlist ID
        # -----------------------------
        upload_playlist = channel_df.iloc[0]["uploads_playlist"]

        logger.info(f"Uploads Playlist ID : {upload_playlist}")

        # -----------------------------
        # Extract Videos
        # -----------------------------
        extract_videos(youtube, upload_playlist)

        logger.info("Data Extraction Completed")

        # -----------------------------
        # Insert CSV Data into Database
        # -----------------------------
        insert_channel()

        insert_playlist()

        insert_videos()

        logger.info("Database Loading Completed Successfully")

        logger.info("=" * 60)
        logger.info("YouTube Data Pipeline Completed Successfully")

        print("\nProject Executed Successfully.")

    except Exception as e:

        logger.exception(f"Pipeline Failed : {e}")

        print("\nPipeline Failed. Check logs/pipeline.log")


if __name__ == "__main__":
    main()