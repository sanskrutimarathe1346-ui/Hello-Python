import re
from collections import Counter
from sklearn.metrics.pairwise import cosine_similarity

def preprocess_text(text):
    # Remove punctuation and convert to lowercase
    text = re.sub(r'[^\w\s]', '', text).lower()
    # Tokenize the text into words
    words = text.split()
    return words

def vectorize_text(text):
    # Create a bag-of-words representation
    word_freq = Counter(text)
    vector = [word_freq[word] for word in set(text)]
    return vector

def calculate_similarity(vector1, vector2):
    # Calculate the cosine similarity between the two vectors
    similarity = cosine_similarity([vector1], [vector2])[0][0]
    return similarity

def detect_plagiarism(text1, text2):
    # Preprocess the input texts
    words1 = preprocess_text(text1)
    words2 = preprocess_text(text2)
    # Vectorize the preprocessed texts
    vector1 = vectorize_text(words1)
    vector2 = vectorize_text(words2)
    # Calculate the similarity between the vectors
    similarity = calculate_similarity(vector1, vector2)
    return similarity

# Example usage:
text1 = "This is a sample text."
text2 = "This is a similar text."
similarity = detect_plagiarism(text1, text2)
print("Similarity:", similarity)
