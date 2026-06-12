# Clarity AI: Complaint Summarizer

A powerful, AI-driven prototype designed to streamline customer support operations for the travel industry. This tool takes raw, unstructured customer complaints and instantly generates structured, actionable summaries, drastically reducing the "Average Handle Time" (AHT) for support agents.

## Key Features

- **Automated Summarization**: Uses Gemini AI to extract the "Core Issue" and "Action Required" from long-form text.
- **Sentiment Analysis**: Immediately flags high-frustration complaints for priority handling.
- **Operational Efficiency**: Standardizes how complaints are logged and processed, ensuring no critical customer issue is missed.

## Tech Stack

- **Language**: Python 3.13+
- **Framework**: Streamlit (UI)
- **AI Model**: Google Gemini (via `google-generativeai`)
- **Environment Management**: `python-dotenv`

## Setup Instructions

### 1. Prerequisites

Ensure you have Python 3.13 or higher installed.

### 2. Clone the repository and Install Dependencies

Clone the repository

git clone https://github.com/SanjaiSK13/clarity-tts.git

Install the required packages using the requirements.txt file:

pip install -r requirements.txt

### 3. API Configuration

Obtain your free Google Gemini API Key from _Google AI Studio._

1. Create a file named .env in the root project directory.

2. Add your key to the .env file as follows:

   GEMINI_API_KEY=your_actual_api_key_here

### 4. Running the application

Launch the prototype in your browser by running:

streamlit run app.py

## How it helps Support Agents

_Prioritization:_ Agents can instantly identify "High-Risk" cancellation threats based on the AI-generated sentiment.

_Speed:_ Reduces time spent reading and categorizing tickets, allowing agents to focus on resolution rather than synthesis.

_Accuracy:_ Ensures that critical details (like booking IDs or specific airline issues) are highlighted consistently.
