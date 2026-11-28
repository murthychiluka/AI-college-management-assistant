# 🎓 College Management AI Assistant

An AI-powered College Management Assistant built using **Python, LangChain, Groq LLM, Streamlit and Amazon RDS MySQL**.

The application allows users to manage student records through natural-language conversations. Instead of writing SQL queries or navigating database tables manually, users can simply interact with the AI assistant to add, view, update and delete student records.

The application uses an LLM-powered agent that understands user requests, selects the appropriate Python tools and executes database operations through predefined CRUD functions.

---

## 📌 Project Overview

Traditional database management applications require users to interact with forms, menus or SQL queries to perform operations.

This project introduces a conversational AI interface where users can communicate with the application using natural language.

For example:

- "Add Ravi, age 21, studying Computer Science."
- "Show all students."
- "What is Aadvik's age?"
- "Update student ID 4 with a new course."
- "Delete student ID 5."

The AI assistant interprets the user's request and determines which database operation needs to be performed.

The application uses LangChain tools to connect the LLM agent with Python functions, while PyMySQL handles communication with the Amazon RDS MySQL database.

## 🎯 Project Objectives

- Build a conversational AI application using an LLM.
- Understand how AI agents work with external tools.
- Integrate Groq LLM with LangChain.
- Implement database CRUD operations using Python and PyMySQL.
- Connect Python applications to Amazon RDS MySQL.
- Implement conversational memory to support follow-up questions.
- Develop an interactive chat interface using Streamlit.
- Understand the integration between LLMs, agents, tools, APIs and databases.

## 🏗️ Application Architecture

```text
                  USER
                    |
                    |
          Natural Language Query
                    |
                    v
             STREAMLIT UI
                    |
                    |
          Conversation History
          (Session State Memory)
                    |
                    v
          LANGCHAIN AI AGENT
                    |
                    |
               GROQ LLM
                    |
          Understands User Intent
                    |
          Selects Appropriate Tool
                    |
          +---------+----------+
          |         |          |
          v         v          v
        CREATE     READ      UPDATE / DELETE
          |         |          |
          +---------+----------+
                    |
                    v
             PYTHON FUNCTIONS
                    |
                    |
                 PyMySQL
                    |
                    v
             AMAZON RDS
               MYSQL DB
                    |
                    v
             DATABASE RESULT
                    |
                    v
             AI RESPONSE
                    |
                    v
              STREAMLIT UI
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and backend logic |
| Groq LLM | Natural-language understanding and tool selection |
| LangChain | Agent creation and tool integration |
| LangChain Tools | Expose Python functions to the AI agent |
| Streamlit | Interactive conversational user interface |
| PyMySQL | Python-to-MySQL database connectivity |
| Amazon RDS MySQL | Cloud-hosted relational database |
| python-dotenv | Environment variable management |
| SQL | Database CRUD operations |
| Git & GitHub | Source code management |

### LLM Provider

**Groq API**

The project uses the Groq API to access an LLM.

Configured model:

`openai/gpt-oss-120b`

The model is initialized through LangChain's `ChatGroq` integration.

## ⚙️ Key Features

### 1. Natural Language Database Operations

Users can interact with the database using normal English sentences.

There is no need for users to understand SQL syntax.

### 2. CREATE – Add Student

Allows users to insert new student records.

Example:

```text
Add Ravi, age 21, studying Computer Science.
```

The AI agent identifies the `add_student_tool` and invokes the corresponding Python function.

### 3. READ – Retrieve Student Records

Allows users to retrieve all student records.

Example:

```text
Show all students.
```

The application executes a SELECT query and returns the records to the user.

### 4. UPDATE – Modify Student Records

Allows users to update existing student information using the student ID.

Example:

```text
Update student ID 4 with the new age 23.
```

### 5. DELETE – Remove Student Records

Allows users to delete student records using the student ID.

Example:

```text
Delete student ID 5.
```

### 6. Conversational Memory

The application maintains conversation history using Streamlit session state.

This allows the AI assistant to understand follow-up questions without requiring users to repeat all previous information.

Example conversation:

```text
User: Add Aadvik, age 11, studying 5th grade.

AI: Aadvik has been added successfully.

User: What is his age?

AI: Aadvik is 11 years old.

User: Which course is he studying?

AI: Aadvik is studying 5th grade.
```

The conversation history is passed to the LangChain agent with each new request.

**Current implementation:** Memory is session-based and stored in Streamlit's session state. It is not yet persistent across browser sessions.

## 🧠 How the AI Agent Works

The application follows a tool-calling approach.

The LLM does not directly execute SQL queries or connect to MySQL.

Instead, it selects predefined Python functions exposed as LangChain tools.

The execution flow is:

1. The user enters a natural-language request in Streamlit.
2. Streamlit sends the request and conversation history to the LangChain agent.
3. The Groq LLM interprets the user's intent.
4. The LLM selects the appropriate tool.
5. LangChain invokes the selected Python function.
6. The Python function executes a parameterized SQL query through PyMySQL.
7. Amazon RDS MySQL performs the requested database operation.
8. The result is returned to the agent.
9. The AI assistant generates a response for the user.
10. Streamlit displays the response and saves it in session history.

## 📂 Project Structure

```text
college-ai-assistant/
│
├── app.py
│
├── agent/
│   ├── __init__.py
│   └── ai_agent.py
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── database/
│   ├── __init__.py
│   └── connection.py
│
├── tools/
│   ├── __init__.py
│   ├── student_tools.py
│   └── langchain_tools.py
│
├── sql/
│   └── schema.sql
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
│
├── test_groq.py
├── test_db.py
├── create_tables.py
└── test_student_tools.py
```

### Explanation of Important Files

| File | Responsibility |
|---|---|
| `app.py` | Streamlit frontend and session-based conversation history |
| `agent/ai_agent.py` | Initializes Groq LLM and creates the LangChain agent |
| `config/settings.py` | Loads environment variables and application configuration |
| `database/connection.py` | Establishes MySQL database connections |
| `tools/student_tools.py` | Contains Python CRUD functions |
| `tools/langchain_tools.py` | Exposes CRUD functions as LangChain tools |
| `sql/schema.sql` | Defines the Students table |
| `.env` | Stores API credentials and database configuration |
| `requirements.txt` | Lists Python dependencies |

## 🗄️ Database Design

**Database:** CollegeDB

**Table:** Students

| Column | Data Type | Description |
|---|---|---|
| Student_ID | INT | Primary key with auto-increment |
| Name | VARCHAR(100) | Student name |
| Age | INT | Student age |
| Course | VARCHAR(50) | Student course or grade |

### SQL Table Creation

```sql
CREATE TABLE IF NOT EXISTS Students (
    Student_ID INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Age INT NOT NULL,
    Course VARCHAR(50) NOT NULL
);
```

### Database Connection

The application connects to Amazon RDS MySQL using PyMySQL.

Database connection parameters are loaded from environment variables rather than hardcoded in the application.

## 🚀 Installation and Setup

### Prerequisites

- Python 3.11 or compatible version
- VS Code or another Python IDE
- Amazon RDS MySQL instance
- Groq API key
- Git

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>

cd college-ai-assistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
DB_HOST=your_rds_endpoint
DB_USER=your_database_username
DB_PASSWORD=your_database_password
DB_NAME=CollegeDB
DB_PORT=3306
```

Replace the placeholders with your actual configuration.

**Security:** Never commit `.env` or expose your Groq API key and database password in GitHub.

### Step 5: Create the Database Table

Ensure that the Amazon RDS MySQL instance is running and accessible from your development machine.

Create the database and Students table using the provided setup scripts:

```powershell
python test_db.py

python create_tables.py
```

Verify that the table has been created successfully.

### Step 6: Run the Application

```powershell
streamlit run app.py
```

Open the local Streamlit URL:

```text
http://localhost:8501
```

## 📦 Requirements

The main dependencies are:

```text
langchain
langchain-groq
pymysql
python-dotenv
streamlit
```

Install them using:

```bash
pip install -r requirements.txt
```

## 🔐 Security Considerations

- API keys and database passwords are maintained in environment variables.
- SQL queries use parameterized inputs to help prevent SQL injection.
- Database access is controlled through Amazon RDS security groups.
- The RDS security group should allow MySQL port 3306 only from trusted sources.
- The `.env` file must be excluded from source control.
- User authentication and authorization are future enhancements.
- Destructive operations such as deleting records should have confirmation safeguards before production use.

## 🧪 Testing Performed

The application has been tested locally.

| Test Case | Expected Result | Status |
|---|---|---|
| Groq API connectivity | Successful LLM response | Passed |
| Amazon RDS connectivity | Successful database connection | Passed |
| Database creation | CollegeDB created | Passed |
| Table creation | Students table created | Passed |
| Add student | New record inserted | Passed |
| View students | Student records retrieved | Passed |
| Update student | Existing record updated | Passed |
| Delete student | Selected record deleted | Passed |
| LangChain tool calling | Appropriate Python tool selected | Passed |
| Streamlit frontend | Chat interface operational | Passed |
| Conversational follow-ups | Previous context understood | Passed |

## 📊 Current Implementation Status

| Component | Status |
|---|---|
| Python backend | Completed |
| Groq LLM integration | Completed |
| LangChain agent | Completed |
| LangChain tool calling | Completed |
| Amazon RDS MySQL integration | Completed |
| Student CRUD operations | Completed |
| Streamlit frontend | Completed |
| Session-based conversational memory | Completed |
| Persistent conversational memory | Planned |
| User authentication | Planned |
| AWS EC2 deployment | Planned |

## 🔮 Future Enhancements

The following improvements are planned:

1. **Persistent Conversational Memory:** Store conversation history in a persistent database so users can continue conversations across sessions.
2. **User Authentication:** Introduce login and role-based access control.
3. **Input Validation:** Add stronger validation for student names, ages, courses and IDs.
4. **Delete Confirmation:** Add explicit user confirmation before deleting records.
5. **Improved Agent Memory:** Implement conversation summarization and controlled context management for longer conversations.
6. **AWS EC2 Deployment:** Host the Streamlit application on Amazon EC2.
7. **Production Architecture:** Keep Amazon RDS private and allow database access from EC2 through security group rules.
8. **Monitoring and Logging:** Introduce application logging and monitoring for operational troubleshooting.

## 💡 Key Learning Outcomes

Through this project, I gained practical experience in:

- Building LLM-powered applications using Python.
- Integrating Groq LLM with LangChain.
- Understanding AI agents and tool-calling workflows.
- Converting Python functions into LangChain tools.
- Implementing CRUD operations using PyMySQL.
- Connecting a Python application to Amazon RDS MySQL.
- Building conversational applications using Streamlit.
- Maintaining conversation history using session state.
- Managing API credentials through environment variables.
- Understanding how LLMs interact with external databases through controlled tools.

## 👨‍💻 Project Summary

This project demonstrates how Generative AI and traditional backend technologies can work together to build an intelligent database management application.

By combining Groq LLM, LangChain agents, Python CRUD functions, Streamlit and Amazon RDS MySQL, users can manage student records through natural-language conversations.

The project provides a practical foundation for developing more advanced AI agents that interact with databases, APIs and cloud infrastructure.

---

**Technologies:** Python | Generative AI | Groq | LangChain | AI Agents | Streamlit | PyMySQL | Amazon RDS MySQL | AWS
