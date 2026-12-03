# AI Troubleshooting Assistant for L1/L2 Support

## 1. About the Project

The AI Troubleshooting Assistant is a Python-based application designed to help L1/L2 support engineers identify and troubleshoot common technical issues.

Users can describe their problems in simple English. The application searches a knowledge base for related issues and uses Google's Gemini AI to generate troubleshooting steps.

The main goal is to make troubleshooting easier, faster, and more consistent.

## 2. Features

- Accepts technical issues in plain English.
- Searches a knowledge base containing 15 sample technical issues.
- Uses TF-IDF and cosine similarity to find relevant issues.
- Uses Gemini AI to generate troubleshooting steps.
- Detects ambiguous issues and asks for more information.
- Handles issues that are not available in the knowledge base.
- Displays knowledge-base references and escalation teams.
- Includes automated tests using Pytest.

## 3. Technologies Used

- Python
- Streamlit
- Scikit-learn
- Google Gemini API
- JSON
- Pytest

## 4. How It Works

1. The user enters a technical problem.
2. The application searches the knowledge base for matching issues.
3. It ranks the results using similarity scores.
4. If multiple results are equally relevant, it asks the user for clarification.
5. If a suitable result is found, the information is sent to Gemini AI.
6. Gemini generates troubleshooting steps using the retrieved information.
7. The application displays the response and its knowledge-base references.

## 5. Project Structure

```text
ai-troubleshooting-assistant/
│
├── app.py
├── check_gemini_connection.py
├── requirements.txt
├── README.md
│
├── knowledge_base/
│   └── issues.json
│
├── modules/
│   ├── retrieval.py
│   └── ai_response.py
│
├── test_ai_response.py
└── test_retrieval.py
```

## 6. How to Run the Project

**Step 1: Clone the repository**

```bash
git clone <your-repository-url>
cd ai-troubleshooting-assistant
```

**Step 2: Create a virtual environment**

```bash
python -m venv env
```

**Step 3: Activate the environment (Windows)**

```powershell
.\env\Scripts\Activate.ps1
```

**Step 4: Install the required packages**

```bash
pip install -r requirements.txt
```

**Step 5: Configure the Gemini API key**

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_api_key_here
```

**Step 6: Start the application**

```bash
streamlit run app.py
```

## 7. Testing

The project uses Pytest to check whether the application works as expected.

Run the tests using:

```bash
python -m pytest -v
```

**Current test result: 28 tests passed.**

The tests cover knowledge-base retrieval, different technical issues, ambiguous queries, unknown issues, and AI response handling.

## 8. Sample Scenarios

**Scenario 1: Payment Pending**

Input: "The payment is pending and the customer has not received confirmation."

Expected result: The application retrieves the relevant payment issue and provides troubleshooting steps.

**Scenario 2: Ambiguous Issue**

Input: "Money was deducted but the payment failed."

Expected result: The application asks for more information instead of guessing the cause.

**Scenario 3: Unknown Issue**

Input: "My laptop screen is broken."

Expected result: The application informs the user that it could not find a relevant solution in the knowledge base.

## 9. Limitations

- The knowledge base contains only 15 sample issues.
- Search is based on text similarity and may not understand every differently worded query.
- AI-generated responses may still contain inaccuracies.
- A Gemini API key and internet connection are required.
- The application does not connect to real production systems or automatically fix issues.

## 10. Future Improvements

- Add more technical issues to the knowledge base.
- Improve search accuracy.
- Integrate with ticketing systems.
- Add user feedback to improve responses.
- Add more advanced troubleshooting capabilities.

## 11. Conclusion

This project demonstrates how Python, information retrieval, and generative AI can be combined to build a simple troubleshooting assistant for technical support engineers.