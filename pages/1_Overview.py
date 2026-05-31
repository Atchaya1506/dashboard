import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Overview", layout="wide")

@st.cache_data
def load_data():
    coursera = pd.read_csv('coursera_clean.csv')
    udemy = pd.read_csv('udemy_clean.csv')
    edx = pd.read_csv('edx_clean.csv')
    coursera['platform'] = 'Coursera'
    udemy['platform'] = 'Udemy'
    edx['platform'] = 'edX'
    c = coursera[['course_title','course_rating','course_difficulty','students_enrolled_clean','platform']].rename(columns={'course_title':'title','course_rating':'rating','course_difficulty':'level','students_enrolled_clean':'enrolled'})
    u = udemy[['course_title','price','num_subscribers','level','platform']].rename(columns={'course_title':'title','num_subscribers':'enrolled'})
    e = edx[['title','Level','enrolled_clean','platform']].rename(columns={'Level':'level','enrolled_clean':'enrolled'})
    return pd.concat([c,u,e], ignore_index=True)

df = load_data()

st.title("📊 Overview — All Platforms")
st.divider()

# KPI
col1,col2,col3,col4 = st.columns(4)
col1.metric("Total Courses", f"{len(df):,}")
col2.metric("Total Students", f"{df['enrolled'].sum()/1e6:.1f}M")
col3.metric("Coursera Courses", "891")
col4.metric("Udemy Courses", "3,672")

st.divider()

# Chart 1 — Platform Bar (Interactive)
col1,col2 = st.columns(2)
with col1:
    st.subheader("🌐 Students by Platform")
    data = df.groupby('platform')['enrolled'].sum().reset_index()
    data.columns = ['Platform','Students']
    data['Students_M'] = (data['Students']/1e6).round(2)
    fig = px.bar(data, x='Platform', y='Students_M',
                 color='Platform',
                 color_discrete_map={'Coursera':'#185FA5','Udemy':'#854F0B','edX':'#0F6E56'},
                 text='Students_M',
                 labels={'Students_M':'Students (Millions)'},
                 title='Total Students by Platform')
    fig.update_traces(texttemplate='%{text:.1f}M', textposition='outside')
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🥧 Platform Course Distribution")
    count = df['platform'].value_counts().reset_index()
    count.columns = ['Platform','Courses']
    fig = px.pie(count, values='Courses', names='Platform',
                 color_discrete_map={'Coursera':'#185FA5','Udemy':'#854F0B','edX':'#0F6E56'},
                 title='Course Distribution by Platform')
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

# Chart 2 — Top 10 Courses
col1,col2 = st.columns(2)
with col1:
    st.subheader("🏆 Top 10 Most Popular Courses")
    top = df.nlargest(10,'enrolled')[['title','enrolled','platform']].copy()
    top['title'] = top['title'].str[:30]
    top['enrolled_M'] = (top['enrolled']/1e6).round(2)
    fig = px.bar(top, x='enrolled_M', y='title',
                 color='platform',
                 color_discrete_map={'Coursera':'#185FA5','Udemy':'#854F0B','edX':'#0F6E56'},
                 orientation='h',
                 text='enrolled_M',
                 labels={'enrolled_M':'Students (Millions)','title':'Course'},
                 title='Top 10 Courses')
    fig.update_traces(texttemplate='%{text:.1f}M')
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=450)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📚 Enrollment by Difficulty")
    level = df.groupby('level')['enrolled'].sum().reset_index()
    level.columns = ['Level','Students']
    level['Students_M'] = (level['Students']/1e6).round(2)
    level = level.sort_values('Students_M', ascending=False).head(6)
    fig = px.bar(level, x='Level', y='Students_M',
                 color='Students_M',
                 color_continuous_scale=['#B5D4F4','#185FA5'],
                 text='Students_M',
                 labels={'Students_M':'Students (Millions)'},
                 title='Students by Difficulty Level')
    fig.update_traces(texttemplate='%{text:.1f}M', textposition='outside')
    fig.update_layout(showlegend=False, height=450)
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("🔍 Search Any Course")
search = st.text_input("Course name type பண்ணு")
if search:
    result = df[df['title'].str.contains(search, case=False, na=False)]
    st.dataframe(result, use_container_width=True)
else:
    st.dataframe(df.head(30), use_container_width=True)
st.download_button("⬇️ Download Data", df.to_csv(index=False), "combined_data.csv", "text/csv")