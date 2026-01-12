import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load data
@st.cache_data
def load_data():
    return pd.read_csv('cleaned_emp.csv')

df = load_data()

st.set_page_config(page_title='Employee Dashboard', layout='wide')
st.title('Employee Analytics Dashboard')

# Layout: 2x2 grid
col1, col2 = st.columns(2)
col3, col4 = st.columns(2)

# Chart 1: Average Salary by Department
with col1:
    st.subheader('Average Salary by Department')
    avg_sal = df.groupby('Dept')['Sal'].mean()
    fig, ax = plt.subplots()
    avg_sal.plot(kind='bar', ax=ax)
    ax.set_ylabel('Average Salary')
    st.pyplot(fig)

# Chart 2: Age Distribution
with col2:
    st.subheader('Age Distribution')
    fig, ax = plt.subplots()
    ax.hist(df['Age'], bins=10)
    ax.set_xlabel('Age')
    ax.set_ylabel('Count')
    st.pyplot(fig)

# Chart 3: Experience vs Salary
with col3:
    st.subheader('Experience vs Salary')
    fig, ax = plt.subplots()
    ax.scatter(df['Experience'], df['Sal'])
    ax.set_xlabel('Experience (Years)')
    ax.set_ylabel('Salary')
    st.pyplot(fig)

# Chart 4: Performance Score by Department
with col4:
    st.subheader('Performance Score by Department')
    fig, ax = plt.subplots()
    df.boxplot(column='Per_score', by='Dept', ax=ax)
    ax.set_xlabel('Department')
    ax.set_ylabel('Performance Score')
    plt.suptitle('')
    st.pyplot(fig)

st.markdown('---')
st.write('Dataset Preview')
st.dataframe(df)
