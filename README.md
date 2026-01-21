🧹 Messy Data Cleaner Using AI

An AI-powered data cleaning tool built with Streamlit + Google Gemini API that automatically detects and fixes messy datasets.
Just paste your raw data (CSV or text) and let the model clean it for you 🚀

🔥 Features

Fixes inconsistent casing

Flags / removes invalid email addresses

Standardizes city names

Handles missing values

Converts age into numeric format

Generates:

✅ Cleaned CSV

📝 Clear explanation of changes

One-click CSV download

Simple & interactive Streamlit UI

🛠 Tech Stack

Python

Streamlit

Pandas

Google Gemini API (LLM)

Environment Variables for API security

📂 Project Structure
📦 messy-data-cleaner
 ┣ 📜 messy_data_cleaner_using_ai.py
 ┣ 📜 README.md

⚙️ Setup Instructions
1️⃣ Clone the repository
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

2️⃣ Install dependencies
pip install streamlit pandas google-generativeai

3️⃣ Set API Key (IMPORTANT)
Windows (PowerShell)
setx GOOGLE_API_KEY "your_api_key_here"

Linux / Mac
export GOOGLE_API_KEY="your_api_key_here"

▶️ Run the App
streamlit run messy_data_cleaner_using_ai.py

🧪 Sample Input
ID, orderDate, customerName, email, city, age
101, 2023-11-20, Alice J, alice@gmail.com, new delhi, 22
102, 12/5/2023, Bob K, bob@@mail, mumbai, twenty
103, Oct 15, 2023, Charlie L, , Bengaluru, 19

📤 Output

Cleaned CSV table

AI explanation of:

What was wrong

How it was fixed

Assumptions made

🧠 How It Works

User pastes messy dataset

Data is sent to Gemini AI

Model:

Cleans data

Formats output strictly

App:

Parses AI response

Displays table

Enables download

📌 Use Cases

Data preprocessing

College projects

Machine learning pipelines

ETL workflows

Analytics prep

🚀 Future Improvements

File upload support (Excel, CSV)

Multiple dataset handling

Custom cleaning rules

Database integration

⭐ Support

If you like this project:

Star ⭐ the repo

Share with friends

Fork & improve it
