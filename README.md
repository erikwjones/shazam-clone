# Shazam Clone

A full-stack music recognition application inspired by Shazam.  
The project implements an audio fingerprinting and search pipeline on the backend, paired with a cross-platform mobile frontend built with Expo.

Given a short audio recording, the system extracts spectral features, generates audio fingerprints, searches a hash database, and returns the most likely matching song.

---

## Project Overview

This project consists of two main components:

- **Backend (Python)**  
  Handles audio preprocessing, fingerprint generation, database storage, and music recognition.
- **Frontend (Expo / React Native)**  
  Provides a mobile interface for recording audio and displaying recognition results.

---

## Backend Architecture

### Audio Processing & Fingerprinting
- Short-Time Fourier Transform (STFT) is used to convert audio signals into the frequency domain.
- Spectral peaks are extracted and organized using constellation mapping.
- Pairs of peaks are hashed into compact fingerprints that are robust to noise and time offsets.

### Search & Recognition
- Fingerprints are stored in a hash-based database.
- Incoming audio samples are fingerprinted and matched against stored hashes.
- A voting-based approach identifies the most likely song match.

---

## Backend File Structure

### Core Logic
- `const_map.py` — Constellation mapping and peak detection
- `hasher.py` — Audio fingerprint (hash) generation
- `search.py` — Music recognition and matching logic

### Data & Utilities
- `dataloader.py` — Loads and manages audio datasets
- `cm_helper.py` — Audio preprocessing and STFT utilities
- `cm_visualizations.py` — Visualization of spectrograms and spectral peaks
- `DBcontrol.py` — Database interface for storing and querying hashes

### API
- `predict_song.py` — Flask API exposing a `/predict` endpoint for music recognition

### Evaluation & Testing
- `test_hash.py` — Validates fingerprint generation
- `test_search.py` — Sends audio samples to the prediction endpoint
- `grid_search.py` / `grid_search.ipynb` — Parameter tuning and performance evaluation
- `parameters.py` / `parameters.json` — Centralized model parameters

---

## Frontend (Expo App)

The frontend is built using **Expo** and **React Native**, enabling cross-platform deployment on iOS, Android, and web.

### Features
- Audio recording from the device
- Submission of recorded audio to the backend
- Display of recognition results
- File-based routing for scalable navigation

### Key Technologies
- Expo
- React Native
- File-based routing (`app/` directory)

---

## Running the Frontend

### Starting the Expo development server

```bash
npx expo start
```

### Compatible apps
- Expo Go
- Android Emulator
- iOS Simulator
- Development builds

---