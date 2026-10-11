# 🚀 Scalable Recommendation Engine

A scalable and modular recommendation system built using **FastAPI**, **Pandas**, and **Collaborative Filtering**.  
This project demonstrates how modern recommendation systems work in real-world applications like Netflix, Amazon, and Spotify.

---

## 📌 Features

- 🔥 Personalized recommendations based on user behavior
- 👥 Collaborative filtering (user similarity-based)
- 🚫 Excludes already watched items
- ⚡ FastAPI backend with REST endpoints
- 📊 Modular and scalable architecture
- 🧠 Fallback to popularity-based recommendations


---

## ⚙️ Tech Stack

- **Backend:** FastAPI
- **Language:** Python
- **Libraries:** Pandas, NumPy, Scikit-learn
- **API Testing:** Swagger UI
- **(Optional)** Frontend: Streamlit

---

## 🧠 How It Works

### 1. Collaborative Filtering
- Finds users with similar rating patterns
- Recommends items liked by similar users

### 2. Recommendation Logic
- Compute similarity based on rating differences
- Select top similar users
- Recommend unseen items with highest ratings

### 3. Fallback System
- If no similar users found → return most popular items

---

## 📊 Dataset

The project uses sample CSV files:

- `users.csv` → user information  
- `items.csv` → movies/products  
- `interactions.csv` → user-item ratings  

---

## 🚀 Getting Started

### 1️⃣ Clone the repository

```bash
git clone https://github.com/sk-bhaskar/scalable-recommendation-engine.git
cd scalable-recommendation-engine
