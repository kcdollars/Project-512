# Project Summary

## Overview
This project builds an emotion and cause detection system using a T5-based natural language model. The system is designed to analyze a sentence, identify the expressed emotion, and extract the cause or stimulus behind that emotion.

## Key Components
- `training.py`: prepares data, defines a custom dataset, and trains a T5 model on emotion-cause pairs.
- `inference.py`: provides a lightweight rule- and keyword-based prediction pipeline for emotion and cause detection when a trained model checkpoint is not available.
- `app.py`: serves a simple web UI and exposes an API endpoint at `/api/analyze` for text analysis.
- `config.py`: stores model training hyperparameters and tokenizer setup.
- `templates/index.html` and `static/*`: front-end assets for the web interface.

## Data and Preprocessing
- The project uses a dataset of sentences annotated with emotions and corresponding causes.
- Training examples are reformatted for T5 as input/output pairs, where the target includes both `<label>` and `<cause>` tokens.
- Example target format: `<'label'> happy <'cause'> being so tiny </s>`.

## Training
- The model uses `T5ForConditionalGeneration` from Hugging Face.
- Configuration values in `config.py` include:
  - `BATCH_SIZE = 1`
  - `EPOCHS = 5`
  - `LEARNING_RATE = 3e-5`
  - `MAX_INPUT_LEN = 50`
  - `MAX_TARGET_LEN = 36`
- The project is structured for training on a small dataset and is intended as a prototype demonstrating multi-task text generation.

## Inference
- If a trained checkpoint is unavailable, `inference.py` falls back to heuristic detection using emotion keywords and cause patterns.
- The web app sends user input text to this inference pipeline and returns emotion, cause, confidence, intensity, and a summary.

## Usage
- Run `app.py` to start the HTTP server.
- Use the browser UI or POST text to `/api/analyze` for emotion-cause analysis.

## Notes
- The current training setup is experimental and uses small batch sizes with a limited dataset.
- Improvements could include better preprocessing, training on more data, enabling no-cause detection, and using a trained checkpoint for inference.
