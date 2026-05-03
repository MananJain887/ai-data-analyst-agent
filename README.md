# 🚀 AI Data Analyst Agent

An **AI-powered data analysis web application** built using **Streamlit** that automatically generates insights, visualizations, and executive summaries from CSV datasets.

---

## 🌐 Live Demo

👉 https://ai-data-analyst-agent-cqyjqkdbfwqbskzmwr6qr2.streamlit.app/

---

## 📌 Overview

This project simulates a **real-world data analyst workflow** by allowing users to upload raw datasets and instantly receive:

* 📊 Visualizations (Bar, Line, Pie charts)
* 🤖 AI-generated insights
* 📉 Risk analysis
* 💡 Actionable recommendations
* 📄 Downloadable PDF reports

It removes manual analysis effort and provides **business-ready insights within seconds**.

---

## 🎯 Problem Statement

In many organizations, analyzing raw CSV data requires:

* Manual cleaning
* Writing code (Python/SQL)
* Creating charts
* Interpreting results

This process is:

* Time-consuming ⏳
* Skill-dependent 🧠
* Not scalable 📉

---

## 💡 Solution

The **AI Data Analyst Agent** automates the entire pipeline:

1. Upload dataset
2. Automatically detect data types
3. Generate relevant charts
4. Extract key insights
5. Highlight risks and trends
6. Provide business recommendations
7. Export results as a professional PDF report

---

## 🔥 Key Features

### 📊 1. Automated Data Visualization

* Horizontal Bar Charts (optimized for readability)
* Line Charts (trend analysis)
* Pie Charts (category distribution)
* Dynamic chart sizing for better UI

---

### 🤖 2. AI-Generated Insights

The system generates structured insights including:

* ✅ **Key Insights**
* ⚠️ **Problems / Risks**
* 💡 **Action Suggestions**
* 🔍 **Explainability (Why these insights?)**
* 🧾 **Executive Summary**

---

### 📄 3. PDF Report Generation

* One-click downloadable report
* Includes:

  * Executive summary
  * AI insights
  * Embedded charts
* Built using `reportlab`

---

### ⚡ 4. Smart Data Handling

* Automatically detects:

  * Numeric columns
  * Categorical columns
* Works with **any CSV dataset** (no hardcoding)

---

### 🎨 5. Clean UI

* Built with Streamlit
* Dark theme support
* Responsive layout
* Simple and user-friendly

---

## 🛠️ Tech Stack

* **Frontend/UI:** Streamlit
* **Backend/Data Processing:** Python
* **Libraries Used:**

  * pandas
  * matplotlib
  * numpy
  * reportlab

---

## 📂 Project Structure

```bash
ai-data-analyst-agent/
│
├── app.py              # Main Streamlit app
├── ai_explainer.py     # AI insights logic
├── main.py             # Helper/entry logic
├── requirements.txt    # Dependencies
├── .gitignore
│
└── data/
    └── employees.csv   # Sample dataset
```

---

## ⚙️ Installation (Run Locally)

```bash
git clone https://github.com/MananJain887/ai-data-analyst-agent.git
cd ai-data-analyst-agent

pip install -r requirements.txt
streamlit run app.py
```

---

## ▶️ How to Use

1. Open the app
2. Upload a CSV file
3. View:

   * Visualizations
   * AI Insights
4. Download PDF report

---

## 📈 Example Use Cases

* Business performance analysis
* Sales data insights
* HR analytics
* Financial trend analysis
* Academic datasets

---

## 🚀 Future Improvements

* Integration with real LLM APIs (OpenAI/GPT)
* Advanced statistical analysis
* Dashboard filters
* Database integration (SQL support)
* Real-time data streaming

---

## 👨‍💻 Author

**Manan Jain**
📧 [mananjain887@gmail.com](mailto:mananjain887@gmail.com)
🔗 GitHub: https://github.com/MananJain887

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!
