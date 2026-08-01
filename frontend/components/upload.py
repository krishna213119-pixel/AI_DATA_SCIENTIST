import streamlit as st



def upload_section():


    st.markdown(

    """

    <div class="card">

    <h2>📂 Dataset Upload</h2>

    </div>

    """,

    unsafe_allow_html=True

    )



    file = st.file_uploader(

        "Upload CSV Dataset",

        type=["csv"]

    )



    user_goal = st.text_area(

        "🎯 What do you want AI to analyze?",

        placeholder=
        """
Example:

Predict customer churn

Find important factors affecting sales

Perform complete EDA

Build ML model
        """

    )



    target_column = st.text_input(

        "🎯 Target Column (optional)",

        placeholder="Example: survived"

    )


    return (

        file,

        user_goal,

        target_column

    )