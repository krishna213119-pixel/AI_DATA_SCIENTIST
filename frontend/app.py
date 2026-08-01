import streamlit as st


from api_client import analyze_dataset

from components.upload import upload_section

from components.result import show_result

from components.style import load_style



st.set_page_config(

    page_title="AI Data Scientist",

    page_icon="🤖",

    layout="wide"

)



load_style()



st.markdown(

"""
<div class="main-title">

🤖 AI DATA SCIENTIST

</div>


<div class="subtitle">

Your Personal AI Powered Data Analysis Assistant

</div>

""",

unsafe_allow_html=True

)



st.write("")



file, goal, target = upload_section()



st.write("")



if st.button(
    "🚀 Analyze Dataset"
):


    if file is None:

        st.warning(
            "Please upload CSV file"
        )


    elif goal.strip()=="":


        st.warning(
            "Please describe your analysis goal"
        )


    else:


        with st.spinner(
            "🧠 AI is analyzing your dataset..."
        ):


            result = analyze_dataset(

                file,

                goal,

                target

            )


        show_result(result)