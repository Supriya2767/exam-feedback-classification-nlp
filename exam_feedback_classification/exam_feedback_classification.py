import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# 1. Load Excel data
df = pd.read_excel("exam_feedback.xlsx")

# 2. Simple rule-based labeling (for training)
def label_feedback(text):
    text = str(text).lower()
    if any(word in text for word in ["easy", "simple", "straightforward"]):
        return "Easy"
    elif any(word in text for word in ["manageable", "average", "tricky"]):
        return "Moderate"
    elif any(word in text for word in ["hard", "tough", "difficult", "lengthy"]):
        return "Difficult"
    else:
        return "Moderate"

# 3. Create labels
df["label"] = df["feedback"].apply(label_feedback)

# 4. Feature & target
X = df["feedback"]
y = df["label"]

# 5. TF-IDF
vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
X_vec = vectorizer.fit_transform(X)

# 6. Train model
model = MultinomialNB()
model.fit(X_vec, y)

# 7. Predict difficulty
df["Predicted_Difficulty"] = model.predict(X_vec)

# 8. Save result
df.to_excel("classified_exam_feedback.xlsx", index=False)

print("✅ Classification completed successfully")
