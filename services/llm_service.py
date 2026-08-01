import os

from dotenv import load_dotenv

from langchain_huggingface import (
    ChatHuggingFace,
    HuggingFaceEndpoint
)


load_dotenv()


class LLMService:

    @staticmethod
    def get_llm():

        api_key = os.getenv(
            "HUGGINGFACEHUB_API_TOKEN"
        )

        if not api_key:

            raise ValueError(
                "HUGGINGFACEHUB_API_TOKEN "
                "is not set."
            )

        endpoint = HuggingFaceEndpoint(
            repo_id="Qwen/Qwen2.5-7B-Instruct",

            huggingfacehub_api_token=api_key,

            temperature=0.1,

            max_new_tokens=400
        )

        llm = ChatHuggingFace(
            llm=endpoint
        )

        return llm