# 🎓 Online Education Platform Analysis Dashboard

A comprehensive data analysis dashboard built with **Python** and **Streamlit** to analyze online courses from **Coursera**, **Udemy**, and **edX**.

---

## 🚀 Live Demo

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app)

---

## 📊 Project Overview

This project analyzes **5,417 online courses** across 3 major platforms to uncover insights about:

- 📈 Course popularity and enrollment trends
- 💰 Price vs student engagement
- 🏫 Top universities and institutions
- 📚 Subject and difficulty level analysis
- ⭐ Rating distributions

---

## 🖥️ Dashboard Pages

| Page | Content |
|------|---------|
| 🏠 Home | Project overview and navigation |
| 📊 Overview | Combined analysis of all 3 platforms |
| 🎓 Coursera | Deep dive — universities, ratings, certificates |
| 💰 Udemy | Price analysis, subjects, free vs paid |
| 🏛️ edX | Institutions, levels, course types |

---

## 🔍 Key Insights

- **Coursera** has the most students — **80.6 Million** 🏆
- **Machine Learning** (Coursera) is the #1 most enrolled course — **3.2M students**
- **Beginner** level courses are most popular across all platforms
- **University of Michigan** is the top institution on Coursera
- **Free courses** can also be top-rated — price ≠ quality
- **CS50** (edX) ranks #3 globally with **2.4M students**

---

## 📁 Project Structure

```
education-dashboard/
├── app.py                  # Main Streamlit app (Home page)
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── coursera_clean.csv      # Cleaned Coursera dataset
├── udemy_clean.csv         # Cleaned Udemy dataset
├── edx_clean.csv           # Cleaned edX dataset
└── pages/
    ├── 1_Overview.py       # Combined platform analysis
    ├── 2_Coursera.py       # Coursera deep analysis
    ├── 3_Udemy.py          # Udemy deep analysis
    └── 4_edX.py            # edX deep analysis
```

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python 3.12 | Core programming language |
| Pandas | Data cleaning & analysis |
| Plotly | Interactive visualizations |
| Streamlit | Web dashboard framework |
| NumPy | Numerical computations |

---

## 📦 Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/education-dashboard.git
cd education-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

### 4. Open in browser
```
http://localhost:8501
```

---

## 📊 Dataset Information

| Platform | Courses | Source |
|----------|---------|--------|
| Udemy | 3,672 | Kaggle |
| Coursera | 891 | Kaggle |
| edX | 854 | Kaggle |
| **Total** | **5,417** | Combined |

### Columns used:
- `course_title` — Course name
- `institution / organization` — University or provider
- `rating` — Course rating (1–5)
- `level / difficulty` — Beginner, Intermediate, Advanced
- `enrolled / subscribers` — Number of students
- `price` — Course price (Udemy)
- `certificate_type` — COURSE / SPECIALIZATION (Coursera)

---

## 📈 Data Cleaning Process

### Coursera
- Removed null values
- Converted `5.3k` → `5300` (students enrolled)
- Removed duplicate courses

### Udemy
- Dropped unnecessary `url` column
- Cleaned `published_timestamp` → date format
- Added `course_type` column (Free / Paid)

### edX
- Converted `"124,980"` → `124980` (comma removal)
- Extracted price from complex strings
- Cleaned course length to numeric weeks

---

## 🎯 Analysis Performed

1. **Course Popularity Analysis** — Most enrolled courses across platforms
2. **Platform Comparison** — Students, courses, engagement per platform
3. **Price vs Enrollment** — Does price affect student count?
4. **Institution Performance** — Top universities by enrollment
5. **Difficulty Level Trends** — Which level attracts most students?
6. **Certificate Type Analysis** — COURSE vs SPECIALIZATION
7. **Subject Category Trends** — Which subjects are booming?
8. **Free vs Paid Analysis** — Quality comparison

---

## 🌟 Features

- ✅ **Interactive Charts** — Hover, zoom, click to filter
- ✅ **Sidebar Filters** — Filter by platform, difficulty, subject
- ✅ **Search Functionality** — Search any course by name
- ✅ **Download Button** — Export filtered data as CSV
- ✅ **Multi-page Dashboard** — Clean navigation
- ✅ **KPI Metrics** — Key numbers at a glance
- ✅ **Responsive Layout** — Works on all screen sizes

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If you found this project helpful, please give it a star!
