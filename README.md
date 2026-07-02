# YouTube Data Extraction using OAuth 2.0

## Project Overview

This project extracts data from the YouTube Data API v3 using OAuth 2.0 authentication.

The application fetches:

- Channel Details
- Playlist Details
- Video Details

The extracted data is stored as CSV files and can be used for data analysis and visualization.

---

## Project Structure

```
youtube_project/
│
├── auth.py
├── youtube_client.py
├── config.py
├── utils.py
├── logger.py
├── main.py
├── extract_channel.py
├── extract_playlists.py
├── extract_videos.py
├── test_db.py
├── .env.example
├── requirements.txt
├── output/
├── credentials/
└── token/
```

---

## Technologies Used

- Python
- YouTube Data API v3
- OAuth 2.0
- Pandas
- PostgreSQL
- DBeaver

---

## Setup Instructions

1. Install the required packages:

```
pip install -r requirements.txt
```

2. Create a `.env` file using `.env.example`.

3. Place your `client_secret.json` file inside the `credentials` folder.

4. Run the application:

```
python main.py
```

---

## Output

The application generates:

- channel.csv
- playlists.csv
- videos.csv

inside the `output` folder.