import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Coursera Analysis", layout="wide")

@st.cache_data
def load():
    return pd.read_csv('coursera_clean.csv')

df = load()

st.title("🎓 Coursera Deep Analysis")
st.divider()

col1,col2,col3,col4 = st.columns(4)
col1.metric("Total Courses", f"{len(df):,}")
col2.metric("Total Students", f"{df['students_enrolled_clean'].sum()/1e6:.1f}M")
col3.metric("Avg Rating", f"{df['course_rating'].mean():.2f} ★")
col4.metric("Top University", "Univ. of Michigan")

st.divider()

difficulty = st.sidebar.multiselect("Difficulty filter", df['course_difficulty'].unique(), default=df['course_difficulty'].unique())
filtered = df[df['course_difficulty'].isin(difficulty)]

col1,col2 = st.columns(2)
with col1:
    st.subheader("🏫 Top 10 Universities")
    uni = filtered.groupby('course_organization')['students_enrolled_clean'].sum().reset_index()
    uni.columns = ['University','Students']
    uni['Students_M'] = (uni['Students']/1e6).round(2)
    uni = uni.nlargest(10,'Students_M')
    fig = px.bar(uni, x='Students_M', y='University',
                 orientation='h', text='Students_M',
                 color='Students_M',
                 color_continuous_scale=['#B5D4F4','#185FA5'],
                 labels={'Students_M':'Students (Millions)'},
                 title='Top Universities by Enrollment')
    fig.update_traces(texttemplate='%{text:.1f}M')
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, showlegend=False, height=450)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("⭐ Rating Distribution")
    fig = px.histogram(filtered, x='course_rating', nbins=20,
                       color_discrete_sequence=['#185FA5'],
                       labels={'course_rating':'Rating'},
                       title='Course Rating Distribution')
    fig.add_vline(x=filtered['course_rating'].mean(), line_dash='dash',
                  line_color='red', annotation_text=f"Avg: {filtered['course_rating'].mean():.2f}")
    fig.update_layout(height=450)
    st.plotly_chart(fig, use_container_width=True)

col1,col2 = st.columns(2)
with col1:
    st.subheader("📜 Certificate Type")
    cert = filtered['course_Certificate_type'].value_counts().reset_index()
    cert.columns = ['Type','Count']
    fig = px.pie(cert, values='Count', names='Type',
                 color_discrete_sequence=['#185FA5','#0F6E56'],
                 title='Certificate Type Distribution')
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📊 Difficulty Level")
    diff = filtered['course_difficulty'].value_counts().reset_index()
    diff.columns = ['Level','Count']
    fig = px.bar(diff, x='Level', y='Count',
                 color='Level', text='Count',
                 color_discrete_sequence=['#185FA5','#0F6E56','#854F0B','#534AB7'],
                 title='Courses by Difficulty Level')
    fig.update_traces(textposition='outside')
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)

col1,col2 = st.columns(2)
with col1:
    st.subheader("🏆 Top 10 Courses")
    top = filtered.nlargest(10,'students_enrolled_clean')[['course_title','students_enrolled_clean']].copy()
    top['course_title'] = top['course_title'].str[:28]
    top['Students_M'] = (top['students_enrolled_clean']/1e6).round(2)
    fig = px.bar(top, x='Students_M', y='course_title',
                 orientation='h', text='Students_M',
                 color_discrete_sequence=['#0F6E56'],
                 labels={'Students_M':'Students (M)','course_title':'Course'},
                 title='Top 10 Courses by Enrollment')
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=450)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📈 Rating by Difficulty")
    rating_level = filtered.groupby('course_difficulty')['course_rating'].mean().reset_index()
    rating_level.columns = ['Level','Avg_Rating']
    rating_level['Avg_Rating'] = rating_level['Avg_Rating'].round(2)
    fig = px.bar(rating_level, x='Level', y='Avg_Rating',
                 color='Level', text='Avg_Rating',
                 color_discrete_sequence=['#185FA5','#0F6E56','#854F0B','#534AB7'],
                 labels={'Avg_Rating':'Average Rating'},
                 title='Average Rating by Difficulty')
    fig.update_traces(textposition='outside')
    fig.update_layout(showlegend=False, yaxis_range=[4.0,5.0], height=450)
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("📋 Coursera Data Explorer")
search = st.text_input("Course search பண்ணு")
if search:
    result = filtered[filtered['course_title'].str.contains(search, case=False, na=False)]
    st.dataframe(result, use_container_width=True)
else:
    st.dataframe(filtered.head(30), use_container_width=True)
st.download_button("⬇️ Download Coursera Data", filtered.to_csv(index=False), "coursera_data.csv", "text/csv")