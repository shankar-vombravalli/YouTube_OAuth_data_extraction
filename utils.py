# Databricks notebook source
import time

from logger import logger
from config import MAX_RETRIES, RETRY_DELAY


def execute_with_retry(api_call):

    for attempt in range(1, MAX_RETRIES + 1):

        try:

            return api_call()

        except Exception as e:

            logger.warning(
                f"Attempt {attempt}/{MAX_RETRIES} failed: {e}"
            )

            if attempt == MAX_RETRIES:

                logger.exception("Maximum retry attempts reached.")

                raise

            wait_time = RETRY_DELAY * attempt

            logger.info(
                f"Retrying after {wait_time} seconds..."
            )

            time.sleep(wait_time)