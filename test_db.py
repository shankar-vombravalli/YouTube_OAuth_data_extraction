# Databricks notebook source
from database.db_connection import get_connection
from logger import logger
connection=get_connection()
logger.info("connected Successfuly!")
connection.close()
logger.info("connection closed")