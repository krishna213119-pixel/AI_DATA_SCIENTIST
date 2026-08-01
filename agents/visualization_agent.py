import os

import matplotlib.pyplot as plt

from state.agent_state import AgentState
from services.data_store import DataStore

class VisualizationAgent:

    @staticmethod
    def create_visualizations(state: AgentState):

        try:
            dataframe = DataStore.dataframe

            os.makedirs(
                "outputs/charts",
                exist_ok=True
            )

            chart_paths = []

            numeric_columns = (
                dataframe
                .select_dtypes(
                    include="number"
                )
                .columns
                .tolist()
            )

            categorical_columns = (
                dataframe
                .select_dtypes(
                    exclude="number"
                )
                .columns
                .tolist()
            )

            if numeric_columns:

                column = numeric_columns[0]

                plt.figure(
                    figsize=(8, 5)
                )

                dataframe[column].plot(
                    kind="hist",
                    bins=20
                )

                plt.title(
                    f"{column} Distribution"
                )

                plt.xlabel(
                    column
                )

                plt.ylabel(
                    "Frequency"
                )

                plt.tight_layout()

                path = (
                    f"outputs/charts/"
                    f"{column}_distribution.png"
                )

                plt.savefig(
                    path
                )

                plt.close()

                chart_paths.append(
                    path
                )

            if categorical_columns:

                column = (
                    categorical_columns[0]
                )

                counts = (
                    dataframe[column]
                    .value_counts()
                    .head(10)
                )

                plt.figure(
                    figsize=(8, 5)
                )

                counts.plot(
                    kind="bar"
                )

                plt.title(
                    f"{column} Distribution"
                )

                plt.xlabel(
                    column
                )

                plt.ylabel(
                    "Count"
                )

                plt.xticks(
                    rotation=45
                )

                plt.tight_layout()

                path = (
                    f"outputs/charts/"
                    f"{column}_distribution.png"
                )

                plt.savefig(
                    path
                )

                plt.close()

                chart_paths.append(
                    path
                )

            if len(numeric_columns) > 1:

                correlation = (
                    dataframe[
                        numeric_columns
                    ]
                    .corr()
                )

                plt.figure(
                    figsize=(8, 6)
                )

                plt.imshow(
                    correlation,
                    aspect="auto"
                )

                plt.colorbar()

                plt.xticks(
                    range(
                        len(
                            numeric_columns
                        )
                    ),
                    numeric_columns,
                    rotation=45
                )

                plt.yticks(
                    range(
                        len(
                            numeric_columns
                        )
                    ),
                    numeric_columns
                )

                plt.title(
                    "Correlation Heatmap"
                )

                plt.tight_layout()

                path = (
                    "outputs/charts/"
                    "correlation_heatmap.png"
                )

                plt.savefig(
                    path
                )

                plt.close()

                chart_paths.append(
                    path
                )

            visualization_results = {
                "charts_created": len(chart_paths),
                "chart_paths": chart_paths,
                "numeric_columns": numeric_columns,
                "categorical_columns": categorical_columns
            }

            return {
                "visualization_results": visualization_results,
                "charts": chart_paths,
                "status": "Visualizations created successfully",
                "error": ""
            }

        except Exception as error:

            return {
                "visualization_results": {},
                "charts": [],
                "status": "Visualization failed",
                "error": str(error)
            }