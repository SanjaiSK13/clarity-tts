### Project Overview: Clarity Airline Intelligence Suite

1. _Executive Summary_

It is an end-to-end data ecosystem designed to transition airline support from a reactive, manual process to a proactive, AI-driven revenue protection engine. By integrating Predictive Analytics with Generative AI, it identifies the root causes of customer churn, quantifies the performance of airline partners, and accelerates ticket resolution.

2. _Methodology & Execution_
   This project is built on a modular pipeline. To reproduce the analysis and deploy the dashboards, execute the files in the following sequence:

A. _The Analytical Pipeline (Jupyter Notebooks in pages/ directory)_
Run these in order to transform raw data into intelligence:

_EDA.ipynb_: Cleans booking logs, validates feature integrity, and performs high-level trend discovery.

_NLP.ipynb_: Performs sentiment extraction, text cleaning, and maps raw feedback into standardized operational categories.

_PM.ipynb_: Applies machine learning to correlate service failures with booking cancellations, identifying "high-lethality" complaint patterns.

B. _Interactive Diagnostic Modules (pages/)_
The pages/ directory hosts the Streamlit dashboard components

_EDA.py:_ Visual Audit. Provides high-level visibility into operational health, including volume trends and demographic segmentation.

_NLP.py:_ Vendor/Channel Diagnostic. Visualizes heatmaps that map complaint categories against airlines and booking channels, pinpointing where friction originates.

_PM.py:_ Revenue Risk Analysis. Monitors "spoilage" trends, identifying which customer issues are most likely to result in cancellations.

3. _The AI-Powered Complaint Summarizer_
   Beyond analytics, this prototype serves as a real-time tool for support teams. It leverages the Gemini 3.5 Flash model to parse complex, multi-paragraph customer complaints into a standardized format:

_Core Issue:_ Immediate problem identification.

_Sentiment:_ Emotional urgency scoring.

_Action Plan:_ Precise technical or procedural instructions for the agent.

_Objective:_ To reduce Average Handle Time (AHT) and ensure consistent, high-quality responses to sensitive passenger issues.

4. _Data Architecture (data/)_
   Our repository maintains a clean separation of concerns for data lineage:

raw/: Source-of-truth CSV files containing unformatted airline logs.
processed/: Cleaned, imputed, and feature-engineered datasets prepared for modeling.

5. _Deployment Instructions (for the streamlit app)_

Environment: Install dependencies via pip install -r requirements.txt.

Configuration: Create a .env file in the root directory and add GEMINI_API_KEY=your_key.

Launch: Run streamlit run main.py.
