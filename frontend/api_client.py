import requests


API_URL = "http://localhost:8000/api/analyze"


def analyze_dataset(
    file,
    user_goal,
    target_column=""
):

    try:

        files = {
            "file": (
                file.name,
                file,
                "text/csv"
            )
        }


        data = {

            "user_goal": user_goal,

            "target_column": target_column

        }


        response = requests.post(
            API_URL,
            files=files,
            data=data
        )


        return response.json()


    except Exception as e:

        return {

            "success":False,

            "error":str(e)

        }