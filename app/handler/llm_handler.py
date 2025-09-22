from datetime import date
from openai import OpenAI
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage, trim_messages
from langchain_core.documents import Document
from langchain_core.tools import tool
from langchain_core.messages import BaseMessage
from langchain_core.pydantic_v1 import BaseModel
from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing_extensions import List, Dict, TypedDict, Optional, Annotated
from typing import Sequence

import uuid
import os
import bs4
import json


class LLMHandler:
    default_user_prompt = (
        "you are an AI to help extract information from the image"
    )
    
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("API key must be provided either as an argument or through the OPENAI_API_KEY environment variable.")
        self.client = OpenAI(api_key=self.api_key)

        self.initiate_model()
        self.system_prompt = self.default_user_prompt
    
    def initiate_model(self, model=os.getenv('DEFAULT_LLM_MODEL')):
        self.model = init_chat_model(model, model_provider="openai")

    def set_system_prompt(self, system_prompt: str):
        self.system_prompt = system_prompt

    def send_prompt(self,user_prompt: str, image_base64: str):
        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(
                content=[
                    {"type": "text", "text": user_prompt},
                    {"type": "image", "source_type": "base64", "data": image_base64, "mime_type": "image/jpg"}  # or use direct URL if hosted
                ]
            )
        ]

        response = self.model.invoke(messages)

        return json.loads(response.content)
    