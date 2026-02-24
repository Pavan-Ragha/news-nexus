import operator 
from typing import Annotated,List, TypeDict
from langgraph.graph import StateGraph ,END
from langchain_core.messages import BaseMessage ,HumanMessage, SystemMessage,AIMessage
from langchain_ollama import ChatOllama