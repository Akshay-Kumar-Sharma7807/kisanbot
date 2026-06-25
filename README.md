# 🌾 KisanBot — AI Crop Advisory

A Streamlit web application powered by **IBM watsonx.ai** and **IBM Granite** models, designed to provide conversational crop advisory to farmers in English and Hindi.

## 🚀 Quick Start (Local Setup)

1. **Install dependencies:**
   Make sure you have Python installed. Then run:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up credentials:**
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Open `.env` and fill in your IBM Cloud API Key and WatsonX Project ID.
   *(Alternatively, you can just enter these details directly in the app's sidebar).*

3. **Run the Streamlit App:**
   ```bash
   streamlit run app.py
   ```

## 🌐 Deploying to Streamlit Cloud (Free)
1. Push this code repository to your GitHub account.
2. Go to [streamlit.io/cloud](https://streamlit.io/cloud) and sign in with GitHub.
3. Click **New App**, select your GitHub repository, set the main file path as `app.py`, and click Deploy.
4. **Important**: Add your WatsonX API Key and Project ID in the Streamlit Cloud **Secrets** settings so the app can access them securely!

## 🤖 IBM watsonx.ai Integration
This app uses the `ibm-watsonx-ai` Python SDK to connect to the **IBM Granite** language model (`ibm/granite-13b-chat-v2`). The model receives context of the conversation and generates intelligent farming advice.

## 🛠 Next Steps (Adding RAG)
To make KisanBot smarter with real crop documents:
- You can extend this application by integrating IBM Watson Discovery or WatsonX Assistant's vector capabilities to fetch answers directly from PDF documents (like ICAR guides).
