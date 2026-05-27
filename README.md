# Phishing Email Detection Model

A machine learning based phishing email detection system using Python, NLP, and cybersecurity keyword analysis.

---

## Features

- Detects phishing emails using Machine Learning
- Displays prediction confidence score
- Detects suspicious phishing keywords
- Detects URLs inside emails
- Generates confusion matrix visualization
- Uses Natural Language Processing (NLP)

---

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Matplotlib
- Seaborn
- Regex

---

## Project Workflow

1. Load phishing email dataset
2. Convert text into numerical vectors
3. Train Naive Bayes ML model
4. Predict phishing or safe emails
5. Analyze suspicious keywords
6. Detect malicious URLs
7. Display confidence score and confusion matrix

---

## Example Output

Input:
```
Urgent! Verify your bank account password immediately at http://secure-bank-login.com
```

Output:
```
Prediction: phishing
Confidence Score: 89.45%

Suspicious Keywords Detected:
- verify
- bank
- password
- urgent

URLs Detected:
- http://secure-bank-login.com
```

---

## Screenshots

### Confusion Matrix
![Confusion Matrix](confusion_matrixes.png.png)

### Prediction Output
![Prediction Output](output.png.png)

### Phishing Detection Result
![Phishing Result](phishing_results.png.png)

---

## Conclusion

This project demonstrates how Machine Learning and Cybersecurity concepts can be combined to detect phishing emails using NLP, suspicious keyword analysis, and URL detection techniques.
