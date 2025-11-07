import streamlit as st
import pandas as pd
import os

# Local file to store the dataset
file_path = "movies_dataset.csv"

# If dataset exists, load it; otherwise create one
if os.path.exists(file_path):
    df = pd.read_csv(file_path)
else:
    df = pd.DataFrame({
        "Movie Name": ["Gadar 2", "Jawan", "Conjuring", "Pathaan", "Stree 2", "Bhoot", "Dangal", "3 Idiots"],
        "Genre": ["Action", "Action", "Horror", "Action", "Comedy", "Horror", "Drama", "Comedy"],
        "Rating": [7.5, 8.0, 9.2, 5.5, 9.9, 7.8, 9.0, 9.5]
    })
    df.to_csv(file_path, index=False)

# App Title
st.title("🎥 Movie Recommendation App")

st.write("Select your preferred movie genre and the app will recommend movies!")

# User input for genre
user_genre = st.text_input("Enter your Preferred Genre (e.g., Action, Comedy, Horror, Drama):")

# Display recommendations
if st.button("Get Recommendations"):
    if user_genre.strip() == "":
        st.warning("⚠️ Please enter a genre.")
    else:
        recommendations = df[df["Genre"].str.lower() == user_genre.lower()]

        if recommendations.empty:
            st.error("❌ No movies found for this genre. Please try another!")
        else:
            st.success(f"✅ Movies found in '{user_genre}' genre:")
            st.dataframe(recommendations)

# Display full dataset
st.subheader("📌 Complete Movie Dataset")
st.dataframe(df)
