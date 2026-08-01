import pandas as pd

from sklearn.compose import (
    ColumnTransformer
)
from services.data_store import DataStore
from sklearn.ensemble import (
    GradientBoostingClassifier,
    GradientBoostingRegressor,
    RandomForestClassifier,
    RandomForestRegressor
)

from sklearn.impute import (
    SimpleImputer
)

from sklearn.linear_model import (
    LinearRegression,
    LogisticRegression
)

from sklearn.metrics import (
    accuracy_score,
    mean_absolute_error,
    r2_score
)

from sklearn.pipeline import (
    Pipeline
)

from sklearn.preprocessing import (
    OneHotEncoder
)

from sklearn.model_selection import (
    train_test_split
)

from state.agent_state import AgentState


class MLAgent:

    @staticmethod
    def train_models(state: AgentState):

        try:
            dataframe = DataStore.dataframe

            target_column = state[
                "target_column"
            ]

            if target_column not in dataframe.columns:

                raise ValueError(
                    f"Target column "
                    f"'{target_column}' "
                    f"was not found"
                )

            dataframe = dataframe.dropna(
                subset=[target_column]
            )

            X = dataframe.drop(
                columns=[target_column]
            )

            y = dataframe[
                target_column
            ]

            numeric_columns = (
                X.select_dtypes(
                    include="number"
                )
                .columns
                .tolist()
            )

            categorical_columns = (
                X.select_dtypes(
                    exclude="number"
                )
                .columns
                .tolist()
            )

            numeric_pipeline = Pipeline(
                steps=[
                    (
                        "imputer",
                        SimpleImputer(
                            strategy="median"
                        )
                    )
                ]
            )

            categorical_pipeline = Pipeline(
                steps=[
                    (
                        "imputer",
                        SimpleImputer(
                            strategy="most_frequent"
                        )
                    ),

                    (
                        "encoder",
                        OneHotEncoder(
                            handle_unknown="ignore"
                        )
                    )
                ]
            )

            preprocessor = (
                ColumnTransformer(
                    transformers=[
                        (
                            "numeric",
                            numeric_pipeline,
                            numeric_columns
                        ),

                        (
                            "categorical",
                            categorical_pipeline,
                            categorical_columns
                        )
                    ]
                )
            )

            unique_values = y.nunique()

            if (
                y.dtype == "object"
                or unique_values <= 10
            ):

                task_type = (
                    "classification"
                )

                models = {
                    "Logistic Regression":
                    LogisticRegression(
                        max_iter=1000
                    ),

                    "Random Forest":
                    RandomForestClassifier(
                        n_estimators=300,
                        random_state=42
                    ),

                    "Gradient Boosting":
                    GradientBoostingClassifier(
                        random_state=42
                    )
                }

            else:

                task_type = "regression"

                models = {
                    "Linear Regression":
                    LinearRegression(),

                    "Random Forest":
                    RandomForestRegressor(
                        n_estimators=300,
                        random_state=42
                    ),

                    "Gradient Boosting":
                    GradientBoostingRegressor(
                        random_state=42
                    )
                }

            X_train, X_test, y_train, y_test = (
                train_test_split(
                    X,
                    y,
                    test_size=0.2,
                    random_state=42
                )
            )

            model_scores = {}

            best_model = None

            best_model_name = ""

            best_score = float("-inf")

            for model_name, model in models.items():

                pipeline = Pipeline(
                    steps=[
                        (
                            "preprocessor",
                            preprocessor
                        ),

                        (
                            "model",
                            model
                        )
                    ]
                )

                pipeline.fit(
                    X_train,
                    y_train
                )

                predictions = (
                    pipeline.predict(
                        X_test
                    )
                )

                if task_type == (
                    "classification"
                ):

                    score = accuracy_score(
                        y_test,
                        predictions
                    )

                else:

                    score = r2_score(
                        y_test,
                        predictions
                    )

                model_scores[
                    model_name
                ] = round(
                    float(score),
                    4
                )

                if score > best_score:

                    best_score = score

                    best_model = pipeline

                    best_model_name = (
                        model_name
                    )

            ml_results = {
                "task_type": task_type,

                "target_column": (
                    target_column
                ),

                "models_tested": (
                    list(
                        models.keys()
                    )
                ),

                "model_scores": (
                    model_scores
                ),

                "best_model": (
                    best_model_name
                ),

                "best_score": round(
                    float(best_score),
                    4
                )
            }

            if task_type == "regression":

                predictions = (
                    best_model.predict(
                        X_test
                    )
                )

                ml_results[
                    "mean_absolute_error"
                ] = round(
                    float(
                        mean_absolute_error(
                            y_test,
                            predictions
                        )
                    ),
                    2
                )


            DataStore.trained_model = best_model

            return {
                "ml_results": ml_results,
                "status": "Model trained successfully",
                "error": ""
            }
        except Exception as error:

            return {
                "ml_results": {},

               

                "status": (
                    "ML training failed"
                ),

                "error": str(error)
            }