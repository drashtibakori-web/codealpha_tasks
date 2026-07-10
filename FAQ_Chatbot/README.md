# FAQ Chatbot using NLP

## Project Description

This project is a FAQ Chatbot developed using Python and Natural Language Processing (NLP). The chatbot answers user questions by comparing them with a predefined FAQ dataset using TF-IDF Vectorization and Cosine Similarity.

This project was developed as part of an AIML Internship.

---

## Objectives

- Build a chatbot for Frequently Asked Questions (FAQs)
- Apply Natural Language Processing techniques
- Match user queries with the most relevant FAQ
- Return the best matching answer

---

## Features

- Reads FAQs from a CSV file
- Text preprocessing using NLTK
- Tokenization
- Stopword Removal
- Lemmatization
- TF-IDF Vectorization
- Cosine Similarity Matching
- Supports common abbreviations like AI, ML and NLP
- Interactive command-line chatbot

---

## Technologies Used

- Python 3.13
- Pandas
- NLTK
- Scikit-learn
- NumPy

---

## Project Structure

```
FAQ_Chatbot/
│
├── chatbot.py
├── requirements.txt
├── README.md
└── data/
    └── faq.csv
```

---

## Installation

1. Clone or download the project.

2. Install the required libraries.

```bash
pip install -r requirements.txt
```

3. Run the chatbot.

```bash
python chatbot.py
```

---

## Sample Conversation

```
==============================================
FAQ CHATBOT USING NLP
==============================================

You : What is AI?

Chatbot :
Artificial Intelligence is the simulation of human intelligence by machines.

You : What is ML?

Chatbot :
Machine Learning is a subset of AI that enables systems to learn from data.

You : exit

Chatbot :
Thank you for using the FAQ Chatbot!
Goodbye!
```

---

## NLP Techniques Used

- Text Preprocessing
- Tokenization
- Stopword Removal
- Lemmatization
- TF-IDF Vectorization
- Cosine Similarity

---

## Future Improvements

- Add a graphical user interface using Streamlit
- Expand the FAQ dataset
- Add speech input and output
- Integrate with a database
- Use Machine Learning models for intent classification

---

## Author

**Name:** Drashti

**Course:** B.Tech (Artificial Intelligence & Machine Learning)

**Project:** FAQ Chatbot using NLP