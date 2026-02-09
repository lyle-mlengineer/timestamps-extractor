# Timestamps-Extractor

## Overview
A web API for creating datasets for pretraining and post-training of a transformer model.

<img src="./assets/snaptube-data.png" class="img-responsive" alt="">

The application extracts timestamps from youtube videos which are then used to create datasets used in the pretraining and postrainingg of transformer based models. This is aimed at teaching begineers how to create data annotation pipelines.The datasets generated are used to:

1. Pre-train a base transfomer model (using the raw video description)
2. Finetune the base transfomer to extract timestamps
3. Further finetune the transformer to follow instructions
4. Finally prefernece tuning.

This application uses regex as well as other pre-trained llms to extract and preprocess the datasets but each data instance can further be refined by a human. The YouTube API is used to process data from youtube.

## Data Formats
- For pretraining, the whole youtube video description is used
- For finetuning for timestmaps extraction, the dataset consists of the raw youtube description as well as the timestamps in json format
- For instruction following, the dataset consists of the system prompt, the instruction, the input and output in json format.

## Getting started
To use this application, you will need a YouTube API key, a computer with python installed.

1. Clone the GitHub repo
```sh
  git clone https://github.com/lyle-mlengineer/timestamps-extractor.git
```
2. Navigate to the project directory:
```sh
cd timestamps-extractor
```
3. Create the environment variables. Add them to the ```.env``` file.
4. Start the application:
```
uvicorn app.main:app
```
5. Navigate to ``http://localhost:8000`` to access the application.

From there you can visit the dashboard, create a new dataset, update settings with your Huggingface API key (to upload dataset), extract and label timestamps.

## The application
- Uses FastApi and vanilla javascript
- Uses the YouTube API to process videos, playlists and channels
- Uses Redis for caching and for background processing
- Uses PostgreSQL for storage

## Usage
A sample web application that uses the transformer model built can be found at [TimeSnap Github Repo](https://github.com/lyle-mlengineer/timesnap)