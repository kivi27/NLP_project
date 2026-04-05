import streamlit as st
import pandas as pd

from nlp_processor import process_text
from vis import word_frequency_plot, wordcloud_plot

# PAGE CONFIG

st.set_page_config(
    page_title="Stemming vs Lemmatization Tool",
    layout="wide",
    page_icon="📚"
)


# SIDEBAR

st.sidebar.title("⚙️ Controls")

show_table = st.sidebar.checkbox("Show Comparison Table", True)
show_freq = st.sidebar.checkbox("Show Word Frequency Plot", True)
show_cloud = st.sidebar.checkbox("Show Word Cloud", True)

max_rows = st.sidebar.slider(
    "Rows to Display",
    min_value=50,
    max_value=500,
    value=200,
    step=50
)


# MAIN TITLE

st.title("📚 Stemming vs Lemmatization Comparison Tool")

st.markdown(
"""
Upload a **text dataset** to compare:
- 🔹 Original Words  
- 🔹 Stemming  
- 🔹 Lemmatization  
"""
)


# FILE UPLOAD

uploaded_file = st.file_uploader(
    "📂 Upload Jungle Book Dataset (.txt)",
    type=["txt"]
)

if uploaded_file:

    with st.spinner("Processing text... ⏳"):

        text = uploaded_file.read().decode("utf-8")

        df = process_text(text)

    st.success("Processing Complete ✅")

   
    # METRICS
    
    total_words = len(df)
    stem_changes = (df["Word"] != df["Stem"]).sum()
    lemma_changes = (df["Word"] != df["Lemma"]).sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("📄 Total Words", total_words)
    col2.metric("🌿 Stem Changes", stem_changes)
    col3.metric("📖 Lemma Changes", lemma_changes)

    
    # TABS SECTION
    
    tab1, tab2, tab3, tab4 = st.tabs([
        "📋 Table",
        "📊 Frequency",
        "☁️ WordCloud",
        "🔎 Search"
    ])

   
    # TABLE TAB
   
    with tab1:

        if show_table:

            st.subheader("📋 Comparison Table")

            st.dataframe(
                df.head(max_rows),
                use_container_width=True
            )

            # Download Button
            csv = df.to_csv(index=False)

            st.download_button(
                label="⬇️ Download Results CSV",
                data=csv,
                file_name="nlp_results.csv",
                mime="text/csv"
            )

   
    # FREQUENCY TAB
    
    with tab2:

        if show_freq:

            st.subheader("📊 Word Frequency")

            fig = word_frequency_plot(df["Word"])
            st.pyplot(fig)

    # ----------------------------
    # WORD CLOUD TAB
    # ----------------------------
    with tab3:

        if show_cloud:

            st.subheader("☁️ Word Cloud")

            fig2 = wordcloud_plot(df["Word"])
            st.pyplot(fig2)

    # ----------------------------
    # SEARCH TAB
    # ----------------------------
    with tab4:

        st.subheader("🔎 Search Word")

        search = st.text_input(
            "Enter word to compare",
            placeholder="Type a word..."
        )

        if search:

            result = df[
                df["Word"].str.lower() == search.lower()
            ]

            if not result.empty:

                st.success(f"Found {len(result)} matches")

                st.dataframe(
                    result.head(50),
                    use_container_width=True
                )

            else:

                st.warning("Word not found")