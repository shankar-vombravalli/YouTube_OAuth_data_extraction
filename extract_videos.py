# Databricks notebook source
import os
import pandas as pd

from logger import logger
from config import OUTPUT_FOLDER
from utils import execute_with_retry


def extract_videos(youtube, upload_playlist_id):

    try:

        logger.info("Starting Video Extraction")

        logger.info(f"Upload Playlist ID: {upload_playlist_id}")

        video_ids = []

        next_page = None

        logger.info("Fetching Video IDs from Upload Playlist")

        while True:

            response = execute_with_retry(

                youtube.playlistItems().list(

                    part="contentDetails",

                    playlistId=upload_playlist_id,

                    maxResults=50,

                    pageToken=next_page

                ).execute

            )

            logger.info("Playlist page fetched successfully.")

            for item in response["items"]:

                video_ids.append(

                    item["contentDetails"]["videoId"]

                )

            next_page = response.get("nextPageToken")

            if not next_page:

                break

        logger.info(f"Total Video IDs Collected: {len(video_ids)}")

        video_data = []

        logger.info("Fetching Video Details")

        for i in range(0, len(video_ids), 50):

            logger.info(f"Fetching Batch {i // 50 + 1}")

            response = execute_with_retry(

                youtube.videos().list(

                    part="snippet,statistics",

                    id=",".join(video_ids[i:i + 50])

                ).execute

            )

            logger.info("Video batch received successfully.")

            for item in response["items"]:

                try:

                    video_data.append({

                        "video_id": item["id"],

                        "title": item.get("snippet", {}).get("title"),

                        "published_at": item.get("snippet", {}).get("publishedAt"),

                        "views": item.get("statistics", {}).get("viewCount"),

                        "likes": item.get("statistics", {}).get("likeCount"),

                        "comments": item.get("statistics", {}).get("commentCount")

                    })

                except Exception as e:

                    logger.warning(

                        f"Skipping Video {item.get('id')} : {e}"

                    )

                    continue

        logger.info(f"Total Videos Extracted: {len(video_data)}")

        df = pd.DataFrame(video_data)

        df.to_csv(

            os.path.join(OUTPUT_FOLDER, "videos.csv"),

            index=False

        )

        logger.info("videos.csv saved successfully.")

        print(df)

        logger.info("Video Extraction Completed Successfully.")

        return df

    except Exception as e:

        logger.exception(f"Video Extraction Failed: {e}")

        raise