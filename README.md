# SpamGuard AI

A modern, responsive web application that provides real-time spam detection. Built with Python, Flask, and scikit-learn, this project demonstrates the integration of a machine learning model with a sleek, professional web interface featuring a dark-mode glassmorphism design.

## Features

- **Real-Time Text Analysis**: Instantly categorizes inputted text messages as either "SPAM" or "LEGITIMATE".
- **Machine Learning Engine**: Powered by a pre-trained scikit-learn model (`model.pkl`) and TF-IDF vectorizer (`vectorizer.pkl`) for accurate natural language processing.
- **Modern User Interface**: Features a premium, dark-mode glassmorphism interface with fluid animations, dynamic color-coded results, and responsive design.
- **RESTful API**: Utilizes a Flask backend exposing a `/predict` endpoint, making the model easily accessible and integrable.
- **Cross-Origin Support**: Configured with Flask-CORS to handle cross-origin resource sharing securely.

## Technologies Used

- **Frontend**: HTML5, CSS3 (Vanilla CSS with Glassmorphism), Vanilla JavaScript
- **Backend**: Python 3, Flask, Flask-CORS
- **Machine Learning**: scikit-learn, pickle (Model Serialization)
- **Data Serialization**: JSON

## Setup and Installation

To run this project locally, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd spam-ai-project
   ```

2. **Install the dependencies:**
   Make sure you have Python installed. You can install the required packages using pip:
   ```bash
   pip install Flask flask-cors scikit-learn
   ```
   *(Alternatively, if a `requirements.txt` is provided: `pip install -r requirements.txt`)*

3. **Run the Application:**
   Start the Flask development server:
   ```bash
   python app.py
   ```

4. **Access the Web App:**
   Simply open the provided localhost link (usually `http://127.0.0.1:50066`) in any modern web browser.

## Usage

- **Analysis Input**: On the main page, type or paste any text message (e.g., an email, SMS, or comment) into the text area.
- **Detection**: Click the "Analyze Text" button to send the text to the machine learning backend.
- **Results**: View the immediate, color-coded result. A green highlight indicates a safe/legitimate message, while a red highlight warns of detected spam patterns.

---
*This project was built to demonstrate full-stack AI application development, from model serialization to interactive frontend design.*
