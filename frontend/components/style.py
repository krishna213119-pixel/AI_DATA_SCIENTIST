import streamlit as st


def load_style():

    st.markdown(
        """
        <style>


        /* Main Background */

        .stApp {

            background:
            radial-gradient(
                circle at top,
                #2b0000,
                #000000 55%
            );

            color:white;

        }



        /* Hide Streamlit menu */

        #MainMenu {

            visibility:hidden;

        }


        footer {

            visibility:hidden;

        }



        /* Title */

        .main-title {

            font-size:50px;

            font-weight:900;

            color:#E50914;

            text-align:center;

            letter-spacing:2px;

        }


        .subtitle {

            text-align:center;

            color:#aaaaaa;

            font-size:18px;

        }



        /* Cards */


        .card {

            background:

            linear-gradient(
                145deg,
                #111,
                #1b1b1b
            );

            padding:25px;

            border-radius:15px;

            border:1px solid #333;

            box-shadow:

            0 0 20px rgba(229,9,20,0.25);

            margin-bottom:20px;

        }



        /* Buttons */

        .stButton button {


            width:100%;

            background:#E50914;

            color:white;

            font-size:18px;

            font-weight:bold;

            border-radius:10px;

            border:none;

            padding:12px;


        }


        .stButton button:hover {


            background:#ff1a1a;

            color:white;

        }



        /* File uploader */


        section[data-testid="stFileUploader"] {


            background:#111;

            border-radius:15px;

            padding:20px;

            border:1px solid #333;

        }



        /* Text area */

        textarea,input {


            background:#111 !important;

            color:white !important;

            border-radius:10px !important;


        }



        </style>

        """,

        unsafe_allow_html=True
    )