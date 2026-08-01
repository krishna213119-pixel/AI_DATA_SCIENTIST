import streamlit as st



def show_result(result):


    if result.get("success"):


        st.success(
            "🎉 Analysis Completed Successfully"
        )



        col1,col2 = st.columns(2)



        with col1:


            st.markdown(

            """

            <div class="card">

            <h3>🎯 Target Column</h3>

            </div>

            """,

            unsafe_allow_html=True

            )


            st.info(

                result["target_column"]

            )



        with col2:


            st.markdown(

            """

            <div class="card">

            <h3>🤖 Model Performance</h3>

            </div>

            """,

            unsafe_allow_html=True

            )


            st.json(

                result["ml_results"]

            )



        st.markdown(

        """

        <div class="card">

        <h2>💡 AI Insights</h2>

        </div>

        """,

        unsafe_allow_html=True

        )
        


        for insight in result["insights"]:


            st.markdown(

            f"""

            🔴 {insight}

            """

            )
           
        st.markdown(
        """
        <div class="card">
        <h2>📊 Data Visualization</h2>
        </div>
        """,
        unsafe_allow_html=True
        )


        charts = result.get("charts", [])
        chart_paths = (
            result
            .get("visualization_results", {})
            .get("chart_paths", [])
        )

        if charts:
            for chart in charts:
                if isinstance(chart, str):
                    st.image(
                        chart,
                        width=None
                    )
                else:
                    st.plotly_chart(
                        chart,
                        use_container_width=True
                    )

        elif chart_paths:
            for chart_path in chart_paths:
                st.image(
                    chart_path,
                    width=None
                )

        else:
            st.info(
                "No visualizations generated"
            )
        

        st.markdown(

        """

        <div class="card">

        <h2>📄 Final AI Report</h2>

        </div>

        """,

        unsafe_allow_html=True

        )



        with st.expander(

            "View Complete Report",

            expanded=True

        ):


            st.write(

                result["final_report"]

            )



    else:


        st.error(

            result.get(

                "error",

                "Unknown error"

            )

        )