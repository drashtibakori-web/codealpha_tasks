# Music Generation AI using LSTM

## Project Overview

Music Generation AI is a deep learning-based project that generates new music automatically using an LSTM (Long Short-Term Memory) neural network.

The system learns musical patterns from MIDI files, analyzes sequences of notes, and creates a new MIDI music composition based on the learned patterns.

---

## Objectives

- To develop an AI system that can generate music automatically.
- To use deep learning techniques for understanding musical sequences.
- To train an LSTM model using MIDI music data.
- To generate new musical compositions in MIDI format.

---

## Features

- Read MIDI music files as input.
- Extract notes and chords from MIDI files.
- Convert musical data into training sequences.
- Train and use an LSTM neural network model.
- Predict the next musical notes.
- Generate new music automatically.
- Save generated music as a MIDI file.

---

## Technologies Used

- Python
- TensorFlow
- Keras
- LSTM Neural Network
- Music21
- NumPy

---

## Project Structure


Music_Generation_AI/
│
├── main.py
├── README.md
├── requirements.txt
│
├── midi_files/
│ ├── song1.mid.mid
│ └── song2.mid.mid
│
├── model/
│ └── music_model.keras
│
└── output/
└── generated_music.mid


---

## Installation Steps

### Step 1: Create Virtual Environment


python -m venv musicai


### Step 2: Activate Virtual Environment

For Windows:


musicai\Scripts\activate


### Step 3: Install Required Libraries


pip install -r requirements.txt


---

## How to Run the Project

Open the project folder in Command Prompt or Terminal.

Activate the virtual environment:


musicai\Scripts\activate


Run the Python file:


python main.py


---

## Working Process

The project works in the following steps:

### 1. MIDI File Reading

The system loads MIDI files from the dataset folder and extracts musical information.

### 2. Data Preprocessing

The extracted notes are converted into a suitable format for training the neural network.

### 3. Training Data Preparation

The system creates sequences of notes that are used as input and output for the LSTM model.

### 4. LSTM Model

The LSTM model learns the relationship between previous notes and predicts the next possible notes.

### 5. Music Generation

After learning patterns, the model generates a new sequence of notes.

### 6. MIDI File Creation

The generated notes are converted into a MIDI file and saved as output.

---

## Model Architecture

The project uses an LSTM-based deep learning model.

Architecture:

- LSTM Layer (128 units)
- Dropout Layer
- LSTM Layer (128 units)
- Dropout Layer
- Dense Output Layer

The model contains approximately 613,784 parameters and learns musical patterns from MIDI sequences.

---

## Dataset

The model is trained using MIDI music files.

The dataset contains musical information such as:

- Notes
- Chords
- Musical sequences
- Timing patterns

Example:


song1.mid.mid
song2.mid.mid


---

## Output

After successful execution, the generated music file is saved at:


output/generated_music.mid


The generated MIDI file can be played using MIDI-compatible software such as MuseScore.

---

## Example Output


Reading MIDI Files

Total MIDI Files: 2

Preprocessing Completed

Total Notes Extracted: 1446

Training Data Prepared Successfully!

Building LSTM Model

Generating New Music

Music Generation Completed!

Music Generated Successfully!

Saved as:
output/generated_music.mid


---

## Requirements

The required Python libraries are listed in:


requirements.txt


Install them using:


pip install -r requirements.txt


---

## Future Improvements

- Train the model with a larger music dataset.
- Generate music for different genres.
- Improve music quality using advanced neural networks.
- Create a web application for AI music generation.
- Add real-time music generation features.

---

## Conclusion

Music Generation AI demonstrates the application of Artificial Intelligence and Deep Learning in the creative field of music.

The LSTM model learns patterns from existing MIDI files and generates new musical compositions automatically.

---

## Author

Music Generation AI Project
---
**Drashti Patel**