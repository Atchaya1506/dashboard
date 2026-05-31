import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="edX Analysis", layout="wide")

@st.cache_data
def load():
    return pd.read_csv('edx_clean.csv')

df = load()

st.title("🏛️ edX Deep Analysis")
st.divider()

col1,col2,col3,col4 = st.columns(4)
col1.metric("Total Courses", f"{len(df):,}")
col2.metric("Total Students", f"{df['enrolled_clean'].sum()/1e6:.1f}M")
col3.metric("Free Courses", f"{(df['course_type_price']=='Free').sum():,}")
col4.metric("Top Institution", "Harvard")

st.divider()

level_filter = st.sidebar.multiselect("Level filter", df['Level'].unique(), default=df['Level'].unique())
filtered = df[df['Level'].isin(level_filter)]

col1,col2 = st.columns(2)
with col1:
    st.subheader("🆓 Free vs Paid")
    price = filtered['course_type_price'].value_counts().reset_index()
    price.columns = ['Type','Count']
    fig = px.pie(price, values='Count', names='Type',
                 color_discrete_map={'Free':'#0F6E56','Paid':'#854F0B'},
                 title='Free vs Paid Courses')
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🏫 Top 10 Institutions")
    inst = filtered.groupby('institution')['enrolled_clean'].sum().reset_index()
    inst.columns = ['Institution','Students']
    inst['Students_M'] = (inst['Students']/1e6).round(2)
    inst = inst.nlargest(10,'Students_M')
    inst['Institution'] = inst['Institution'].str[:20]
    fig = px.bar(inst, x='Students_M', y='Institution',
                 orientation='h', text='Students_M',
                 color='Students_M',
                 color_continuous_scale=['#B5D4F4','#185FA5'],
                 labels={'Students_M':'Students (M)'},
                 title='Top Institutions by Enrollment')
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)

col1,col2 = st.columns(2)
with col1:
    st.subheader("📊 Level Distribution")
    lev = filtered['Level'].value_counts().reset_index()
    lev.columns = ['Level','Count']
    fig = px.bar(lev, x='Level', y='Count',
                 color='Level', text='Count',
                 color_discrete_sequence=['#185FA5','#0F6E56','#854F0B','#534AB7'],
                 title='Courses by Level')
    fig.update_traces(textposition='outside')
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🏆 Top 10 Courses")
    top = filtered.nlargest(10,'enrolled_clean')[['title','enrolled_clean']].copy()
    top['title'] = top['title'].str[:25]
    top['Students_M'] = (top['enrolled_clean']/1e6).round(2)
    fig = px.bar(top, x='Students_M', y='title',
                 orientation='h', text='Students_M',
                 color_discrete_sequence=['#0F6E56'],
                 labels={'Students_M':'Students (M)','title':'Course'},
                 title='Top 10 Courses')
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=400)
    st.plotly_chart(fig, use_container_width=True)

col1,col2 = st.columns(2)
with col1:
    st.subheader("📚 Subject Distribution")
    subj = filtered['subject'].value_counts().head(8).reset_index()
    subj.columns = ['Subject','Count']
    subj['Subject'] = subj['Subject'].str[:20]
    fig = px.bar(subj, x='Count', y='Subject',
                 orientation='h', text='Count',
                 color='Count',
                 color_continuous_scale=['#B5D4F4','#185FA5'],
                 title='Top Subjects')
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, showlegend=False, height=450)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🔄 Course Type")
    ctype = filtered['course_type'].value_counts().reset_index()
    ctype.columns = ['Type','Count']
    fig = px.pie(ctype, values='Count', names='Type',
                 color_discrete_sequence=['#185FA5','#0F6E56','#854F0B'],
                 title='Course Type Distribution')
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=450)
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("📋 edX Data Explorer")
search = st.text_input("Course search பண்ணு")
if search:
    result = filtered[filtered['title'].str.contains(search, case=False, na=False)]
    st.dataframe(result, use_container_width=True)
else:
    st.dataframe(filtered.head(30), use_container_width=True)
st.download_button("⬇️ Download edX Data", filtered.to_csv(index=False), "edx_data.csv", "text/csv")