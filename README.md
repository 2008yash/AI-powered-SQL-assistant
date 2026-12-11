
# 🧠 AI-Powered SQL Assistant

An AI-powered SQL Assistant built using Python, Streamlit, SQLite, and OpenAI.

The application allows users to interact with a student database using simple English questions.

The AI converts natural language questions into SQLite SQL queries and executes them to display database results.

## 🚀 Features

- Natural Language to SQL Conversion
- AI-powered SQL Generation
- SQLite Database Integration
- Automatic Database Initialization
- Real-time Query Execution
- Interactive Streamlit Interface
- SQL Query Display
- Database Result Visualization
- Error Handling
- Read-only SQL Execution for Database Safety

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- OpenAI API
- Python-dotenv

## 📂 Project Structure

AI-Powered-SQL-Assistant/

    ├── apps2.py
    ├── requirements.txt
    ├── README.md
    ├── .env
    └── student.db

## ⚙️ Installation

### 1. Clone the repository

    git clone https://github.com/YOUR-USERNAME/AI-Powered-SQL-Assistant.git

### 2. Open the project directory

    cd AI-Powered-SQL-Assistant

### 3. Install dependencies

    pip install -r requirements.txt

### 4. Configure your API key

Create a file named `.env` in the project directory.

Add:

    OPENAI_API_KEY=your_new_api_key_here

Never upload your `.env` file to GitHub.

### 5. Run the application

    streamlit run apps2.py

## 🗄️ Database Structure

Table Name: STUDENT

| Column | Data Type |
|--------|-----------|
| NAME | TEXT |
| CLASS | TEXT |
| SECTION | TEXT |
| MARKS | INTEGER |

The database is automatically created when the application runs for the first time.

## 💡 Example Questions

1. Show all students.
2. Find students who scored more than 80 marks.
3. Display students from section A.
4. Show the highest marks.
5. Count the total number of students.
6. Sort students according to their marks.
7. Find students studying Power BI.

## 🔄 How It Works

1. User enters a question in simple English.
2. Streamlit sends the question to the Python application.
3. Python sends the question to the OpenAI API.
4. AI generates an SQLite SQL query.
5. Python executes the generated query.
6. SQLite returns the database results.
7. Streamlit displays the results to the user.

## 🔐 Security

- API keys are stored using environment variables or Streamlit Secrets.
- API keys must never be committed to GitHub.
- Only read-only SQL queries are permitted.
- SQLite query-only mode protects the database from modifications.

## 🎯 Project Objective

The main objective of this project is to make SQL database interaction easier for beginners and students by allowing them to communicate with databases using natural language instead of manually writing SQL queries.

## 👨‍💻 Author

AI-Powered SQL Assistant

Developed using Python, Streamlit, SQLite and OpenAI.
