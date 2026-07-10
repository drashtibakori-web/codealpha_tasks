# ============================================
# FAQ Chatbot using NLP and Cosine Similarity
# Internship Project - AIML
# ============================================

import streamlit as st
import pandas as pd
import nltk
import string

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Download NLTK data
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
nltk.download("wordnet")


# Page settings
st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖"
)


# Title
st.title("🤖 FAQ Chatbot using NLP")
st.write("Ask any question related to the FAQ dataset.")


# Load dataset
faq_data = pd.read_csv("data/faq.csv")


# Check CSV columns
faq_data.columns = faq_data.columns.str.strip()


# Initialize NLP tools
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words("english"))


# Text preprocessing function
def preprocess_text(text):

    text = str(text).lower()

    text = text.replace("ai", "artificial intelligence")
    text = text.replace("ml", "machine learning")
    text = text.replace("nlp", "natural language processing")

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = word_tokenize(text)

    words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(words)



# Apply preprocessing
faq_data["Processed_Question"] = faq_data["Question"].apply(
    preprocess_text
)


# TF-IDF Vectorization
vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(
    faq_data["Processed_Question"]
)


# Chatbot function
def chatbot_response(user_question):

    processed_question = preprocess_text(user_question)

    user_vector = vectorizer.transform(
        [processed_question]
    )

    similarity_scores = cosine_similarity(
        user_vector,
        tfidf_matrix
    )

    best_match_index = similarity_scores.argmax()

    best_score = similarity_scores[0][best_match_index]


    if best_score >= 0.30:

        answer = faq_data.iloc[best_match_index]["Answer"]

        return answer, best_score

    else:

        return (
            "Sorry! Answer is not available.",
            best_score
        )



# User input box
user_question = st.text_input(
    "Enter your question"
)


# Button
if st.button("Ask"):

    if user_question.strip() == "":

        st.warning(
            "Please enter a question."
        )

    else:

        answer, score = chatbot_response(
            user_question
        )

        st.success(answer)

        st.info(
            f"Similarity Score: {score:.2f}"
        )



# Show dataset option
with st.expander("View FAQ Dataset"):

    st.dataframe(
        faq_data[["Question", "Answer"]]
    )



# Footer
st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;">

    FAQ Chatbot using NLP  

    Internship Project - AIML  

    Developed by <b>Drashti Patel</b> using Python, Streamlit, NLTK & Scikit-learn

    </div>
    """,
    unsafe_allow_html=True
)