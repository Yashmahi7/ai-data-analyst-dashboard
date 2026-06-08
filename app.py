import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Data Analyst Agent", layout="wide")

st.title("Data Analyst Agent")
st.write("Upload a CSV file and analyze it without API key.")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.sidebar.header("Filters")

    selected_year = st.sidebar.selectbox(
        "Select Year",
        ["All"] + sorted(df["Year"].dropna().unique().tolist())
    )

    selected_genre = st.sidebar.selectbox(
        "Select Genre",
        ["All"] + sorted(df["Genre"].dropna().unique().tolist())
    )

    if selected_year != "All":
        df = df[df["Year"] == selected_year]

    if selected_genre != "All":
        df = df[df["Genre"] == selected_genre]

    st.subheader("Dashboard KPIs")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Movies", len(df))

    with col2:
        st.metric("Average Budget", round(df["Budget"].mean(), 2))

    with col3:
        st.metric("Average World Gross", round(df["WorldGross"].mean(), 2))

    with col4:
        st.metric("Average Audience Score", round(df["AudienceScore"].mean(), 2))

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    csv = df.to_csv(index=False)

    st.download_button(
        "📥 Download Filtered Dataset",
        csv,
        "filtered_movies.csv",
        "text/csv"
    )

    st.subheader("Dataset Information")

    info1, info2, info3 = st.columns(3)

    with info1:
        st.metric("Rows", df.shape[0])

    with info2:
        st.metric("Columns", df.shape[1])

    with info3:
        st.metric("Missing Values", int(df.isnull().sum().sum()))

    st.subheader("Column Names")
    st.write(list(df.columns))

    st.subheader("Numerical Statistics")
    st.dataframe(df.describe())

    st.subheader("Movies by Genre")

    genre_count = df["Genre"].value_counts().reset_index()
    genre_count.columns = ["Genre", "Count"]

    fig_genre = px.pie(
        genre_count,
        values="Count",
        names="Genre",
        title="Movies by Genre Distribution"
    )

    st.plotly_chart(fig_genre, use_container_width=True)

    st.subheader("Ask Questions About Your Dataset")

    question = st.text_input("Ask a question")

    if question:
        q = question.lower()

        if "average budget" in q:
            st.success(f"Average Budget: {df['Budget'].mean():,.2f}")

        elif "average worldgross" in q or "average world gross" in q:
            st.success(f"Average World Gross: {df['WorldGross'].mean():,.2f}")

        elif "top 10 movies by worldgross" in q or "top 10 movies by world gross" in q:

            result = df.sort_values(
                by="WorldGross",
                ascending=False
            ).head(10)

            st.dataframe(result)

            fig = px.bar(
                result,
                x="Movie",
                y="WorldGross",
                title="Top 10 Movies by World Gross"
            )

            st.plotly_chart(fig, use_container_width=True)

        elif "budget vs worldgross" in q or "budget vs world gross" in q:

            fig = px.scatter(
                df,
                x="Budget",
                y="WorldGross",
                hover_name="Movie",
                title="Budget vs World Gross"
            )

            st.plotly_chart(fig, use_container_width=True)

        elif "highest profitability" in q:
            movie = df.loc[df["Profitability"].idxmax()]
            st.success("Movie with Highest Profitability")
            st.write(movie)

        elif "highest budget" in q:
            movie = df.loc[df["Budget"].idxmax()]
            st.success("Movie with Highest Budget")
            st.write(movie)

        elif "average audience" in q or "average audience score" in q:
            st.success(f"Average Audience Score: {df['AudienceScore'].mean():,.2f}")

        elif "average rotten" in q or "average rotten tomatoes" in q:
            st.success(f"Average Rotten Tomatoes Score: {df['RottenTomatoes'].mean():,.2f}")

        elif "movies in 2010" in q:
            result = df[df["Year"] == 2010]
            st.dataframe(result)

        elif "total movies" in q or "how many movies" in q:
            st.success(f"Total Movies: {df.shape[0]}")

        else:
            st.warning("Question not supported yet. Try the examples below.")

    st.subheader("Example Questions You Can Ask")

    st.write("""
    - What is the average Budget?
    - What is the average WorldGross?
    - Show top 10 movies by WorldGross
    - Budget vs WorldGross
    - Which movie has highest Profitability?
    - Which movie has highest Budget?
    - What is the average Audience Score?
    - What is the average Rotten Tomatoes score?
    - How many movies are in the dataset?
    - Show movies in 2010
    """)

else:
    st.info("Please upload a CSV file to start.")