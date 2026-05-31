import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Udemy Analysis", layout="wide")

@st.cache_data
def load():
    return pd.read_csv('udemy_clean.csv')

df = load()

st.title("💰 Udemy Deep Analysis")
st.divider()

col1,col2,col3,col4 = st.columns(4)
col1.metric("Total Courses", f"{len(df):,}")
col2.metric("Total Students", f"{df['num_subscribers'].sum()/1e6:.1f}M")
col3.metric("Avg Price", f"${df[df['price']>0]['price'].mean():.0f}")
col4.metric("Free Courses", f"{(df['price']==0).sum():,}")

st.divider()

subject_filter = st.sidebar.multiselect("Subject filter", df['subject'].unique(), default=df['subject'].unique())
filtered = df[df['subject'].isin(subject_filter)]

col1,col2 = st.columns(2)
with col1:
    st.subheader("🆓 Free vs Paid")
    paid = filtered['price'].apply(lambda x: 'Free' if x==0 else 'Paid').value_counts().reset_index()
    paid.columns = ['Type','Count']
    fig = px.pie(paid, values='Count', names='Type',
                 color_discrete_map={'Free':'#0F6E56','Paid':'#185FA5'},
                 title='Free vs Paid Courses')
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📚 Subject by Enrollment")
    subj = filtered.groupby('subject')['num_subscribers'].sum().reset_index()
    subj.columns = ['Subject','Students']
    subj['Students_K'] = (subj['Students']/1000).round(1)
    fig = px.bar(subj, x='Subject', y='Students_K',
                 color='Subject', text='Students_K',
                 color_discrete_sequence=['#185FA5','#0F6E56','#854F0B','#534AB7'],
                 labels={'Students_K':'Students (K)'},
                 title='Enrollment by Subject')
    fig.update_traces(textposition='outside')
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)

col1,col2 = st.columns(2)
with col1:
    st.subheader("💵 Price vs Subscribers")
    sample = filtered[filtered['price']>0].sample(min(300,len(filtered[filtered['price']>0])))
    fig = px.scatter(sample, x='price', y='num_subscribers',
                     color='subject', hover_data=['course_title'],
                     labels={'price':'Price ($)','num_subscribers':'Subscribers'},
                     title='Price vs Subscribers (Paid Courses)')
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📊 Level Distribution")
    lev = filtered['level'].value_counts().reset_index()
    lev.columns = ['Level','Count']
    fig = px.bar(lev, x='Level', y='Count',
                 color='Level', text='Count',
                 color_discrete_sequence=['#185FA5','#0F6E56','#854F0B','#534AB7'],
                 title='Courses by Level')
    fig.update_traces(textposition='outside')
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)

col1,col2 = st.columns(2)
with col1:
    st.subheader("🏆 Top 10 Courses")
    top = filtered.nlargest(10,'num_subscribers')[['course_title','num_subscribers','subject']].copy()
    top['course_title'] = top['course_title'].str[:25]
    top['Sub_K'] = (top['num_subscribers']/1000).round(1)
    fig = px.bar(top, x='Sub_K', y='course_title',
                 color='subject', orientation='h', text='Sub_K',
                 labels={'Sub_K':'Subscribers (K)','course_title':'Course'},
                 title='Top 10 Courses')
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=450)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("💬 Reviews vs Subscribers")
    sample2 = filtered.sample(min(300,len(filtered)))
    fig = px.scatter(sample2, x='num_reviews', y='num_subscribers',
                     color='subject', hover_data=['course_title'],
                     labels={'num_reviews':'Reviews','num_subscribers':'Subscribers'},
                     title='Reviews vs Subscribers')
    fig.update_layout(height=450)
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("📋 Udemy Data Explorer")
search = st.text_input("Course search பண்ணு")
if search:
    result = filtered[filtered['course_title'].str.contains(search, case=False, na=False)]
    st.dataframe(result, use_container_width=True)
else:
    st.dataframe(filtered.head(30), use_container_width=True)
st.download_button("⬇️ Download Udemy Data", filtered.to_csv(index=False), "udemy_data.csv", "text/csv")