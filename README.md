SpamGuard – Spam Message Detection System:

Machine Learning Based SMS Classification Application:

1. Project Overview:

SpamGuard is a Machine Learning based application developed to identify unwanted SMS messages. It automatically classifies text messages into two categories: Spam and Ham (Normal).

The system uses the Multinomial Naive Bayes algorithm to analyze message text and predict its category. A user-friendly web interface has been developed using Streamlit.

2. Project Objectives:

- Automatically detect unwanted SMS messages.
- Classify messages as Spam or Normal.
- Apply Machine Learning techniques to text classification.
- Evaluate the performance of the trained model.
- Provide an easy-to-use graphical interface.

3. Key Features:

- SMS spam and normal message classification.
- Machine Learning based prediction.
- Text processing using CountVectorizer.
- Professional Streamlit user interface.
- Fast prediction for user-entered messages.
- Saved model for reuse without retraining.

4. Technologies Used:

| Technology | Purpose |
|---|---|
| Python | Main Programming Language |
| Pandas | Dataset Handling |
| NumPy | Numerical Operations |
| Scikit-learn | Machine Learning |
| Streamlit | Web Application Interface |
| Joblib | Model and Vectorizer Storage |
| Visual Studio Code | Development Environment |

5. Dataset Information:

The project uses the SMS Spam Collection Dataset.

Category| Messages
Normal (Ham)| 4,825
Spam| 747
Total| 5,572

The dataset contains labelled SMS messages used for training and testing the model.

6. Machine Learning Algorithm:

Multinomial Naive Bayes

Multinomial Naive Bayes is a supervised Machine Learning algorithm commonly used for text classification. It learns patterns from labelled messages and predicts whether a new message is Spam or Normal.

7. Project Methodology:

The project follows these steps:

1. Dataset collection and loading.
2. Data preprocessing.
3. Separation of features and labels.
4. Training and testing data splitting.
5. Text vectorization using CountVectorizer.
6. Model training using Multinomial Naive Bayes.
7. Model evaluation.
8. Saving the trained model and vectorizer.
9. Developing the Streamlit application.
10. Testing message predictions.

8. Model Performance:

The dataset was divided into 80% training data and 20% testing data.

Description| Result
Training Messages| 4,457
Testing Messages| 1,115
Model Accuracy| 99.19%

The model was evaluated using Accuracy, Precision, Recall, F1-Score and Confusion Matrix.

9. Project Structure:

Spam-Message-Detection/
│
├── app.py
├── spam_detection.py
├── spam_model.pkl
├── vectorizer.pkl
└── README.md

The SMS dataset is used by the training script and is not included in this repository.

10. Installation and Requirements:

Install Python and the required libraries:

pip install pandas numpy scikit-learn streamlit joblib

11. How to Run the Application:

Open the project folder in Visual Studio Code.

Run the following command in the terminal:

python -m streamlit run app.py

The application will open in your web browser.

12. How to Use:

1-Open the SpamGuard application.

2-Enter or paste an SMS message in the message input area.

3-Click the Analyze Message button.

4-The trained model analyzes the message.

5-The result is displayed as Spam or Normal.

13. Limitations:

- The model is trained on a particular SMS dataset.
- New types of spam messages may not always be detected correctly.
- The application is designed for text-based SMS classification.
- Predictions may sometimes be incorrect.

14. Future Improvements:

- Support for multiple languages.
- Addition of more training data.
- Comparison with other Machine Learning algorithms.
- Improved text preprocessing.
- Development of a mobile application.

15. Conclusion:

SpamGuard demonstrates the practical use of Machine Learning in SMS spam detection. The system uses Multinomial Naive Bayes and CountVectorizer to classify messages into Spam and Normal categories.

The trained model achieved 99.19% accuracy on the test dataset. The Streamlit interface makes it easy for users to enter messages and view predictions.

16. Dataset Reference:

SMS Spam Collection Dataset – UCI Machine Learning Repository.

https://archive.ics.uci.edu/dataset/228/sms+spam+collection

---

Project: SpamGuard – Spam Message Detection System

Developed Using: Python, Scikit-learn and Streamlit

## Application Screenshot

![SpamGuard Application](spamguard_demo.png)
