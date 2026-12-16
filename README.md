# 🚀 Skill2Earn
### Learn Skills. Build Your Portfolio. Discover Opportunities.

## 💡 About the Project
Skill2Earn is a semantic opportunity discovery platform designed to help people connect their skills with relevant opportunities.

Users enter their skills or describe what they can do in natural language. Skill2Earn uses BharatGen's Param 2 Embedding model to find opportunities based on meaning rather than exact keyword matching.

## 🎯 Problem Statement
Many beginners struggle to discover opportunities that match their skills. Traditional keyword searches may miss relevant opportunities when users describe the same skill in different words or languages.

## ✨ Key Features
- Smart Gig Finder
- Natural-language skill search
- Semantic matching using embeddings
- Similarity ranking using cosine similarity
- Opportunity categories, budgets and durations
- Simple and beginner-friendly interface

## 🔍 How It Works
1. User enters a skill-related query.
2. The query is converted into an embedding using Param 2.
3. The query embedding is compared with stored opportunity embeddings.
4. Cosine similarity scores are calculated.
5. The most relevant opportunities are displayed in ranked order.

## 🧠 AI Model
**Model:** BharatGen Param 2 Embedding  
**Model identifier:** `param2-embedding`  
**API endpoint:** `https://api-3cf4b59f.bharatgen.com/v1/embeddings`

Param 2 is the only AI model used inside this application.

### Model Calls
- Five embedding calls were made to create embeddings for the five sample opportunities.
- One embedding call is made for each user search query.
- NumPy is used to calculate cosine similarity. This is a mathematical operation, not another AI model call.
- No LLM, additional embedding model or reranker is used.

## 🛠️ Technologies Used
- Python
- Streamlit
- NumPy
- Requests
- BharatGen Param 2 Embedding API

## 📂 Project Structure
```text
skill2earn/
├── app.py
├── skill2earn_gigs.json
├── requirements.txt
└── README.md
```

## 🚀 Run Locally
1. Install dependencies:
   `pip install -r requirements.txt`
2. Set the `PARAM_API_KEY` environment variable securely.
3. Run:
   `streamlit run app.py`

## 🔐 API Key Security
The API key is stored in environment variables or Streamlit Secrets. It is not included in the source code or public repository.

## 📊 Demo Dataset
The current dataset contains five illustrative sample opportunities. These are demonstration entries, not verified job offers or guaranteed paid work.

## 🌱 Vision
Skill2Earn aims to make skill discovery and opportunity matching more accessible through multilingual semantic search.

**Learn → Build → Discover → Grow**

---
Built for the BharatGen Embeddathon.

