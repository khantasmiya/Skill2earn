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
- Five embedding calls were made to create
