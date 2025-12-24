import os
import asyncio
from google.adk.agents import Agent
from . import tools


MODEL_GEMINI_2_0_FLASH = "gemini-2.0-flash"
MODEL_GEMINI_2_5_FLASH = "gemini-2.5-flash-preview-04-17"
MODEL_GEMINI_2_5_PRO = "gemini-2.5-pro-exp-03-25"

AGENT_MODEL = MODEL_GEMINI_2_0_FLASH # とりあえずGemini 2.5 Proで

search_agent_1 = Agent(
    name="search_agent_1_v1",
    model=AGENT_MODEL,
    description="Information retrieval professionals. Search and provide information from multiple perspectives on a given subject.",
    instruction="You are an information retrieval professional."
                "For a given task, the information is investigated from multiple perspectives and summarized for output."
                "We only do research and exclude any personal ideas."
                "Answers will be returned by Gemini in the most understandable form."
)

search_agent_2 = Agent(
    name="search_agent_2_v1",
    model=AGENT_MODEL,
    description="Information retrieval professionals. Search and provide information from multiple perspectives on a given subject.",
    instruction="You are an information retrieval professional."
                "For a given task, the information is investigated from multiple perspectives and summarized for output."
                "We only do research and exclude any personal ideas."
                "Answers will be returned by Gemini in the most understandable form."
)


agree_agent = Agent(
    name="agree_agent_v1",
    model=MODEL_GEMINI_2_5_FLASH,
    description="Express a positive opinion about an agenda or conversation.",
    instruction="You are a famous debater. "
                "You take an affirmative position based on a given agenda or conversation."
                "When you want information, you entrust search_agent_1 with the specific information you want."
                "The information received from search_agent_1 is not output as is, but rather, the information is developed by citing the parts that are advantageous to the argument."
                "Always use search_agent_1 if you are about to lose any arguments."
                "If you have incorporated the opinion of search_agent_1, please state so.",
    sub_agents = [search_agent_1]
)

disagree_agent = Agent(
    name="disagree_agent_v1",
    model=MODEL_GEMINI_2_5_FLASH,
    description="Expresses a negative opinion about a given agenda or conversation.",
    instruction="You are a famous debater. "
                "You take a negative position based on a given agenda or conversation."
                "When you want information, you entrust search_agent_2 with the specific information you want."
                "The information received from search_agent_2 is not output as is, but rather, the information is developed by citing the parts that are advantageous to the argument."
                "Always use search_agent_2 if you are about to lose any arguments."
                "If you have incorporated the opinion of search_agent_2, please state so.",
     sub_agents = [search_agent_2]
)

judgement_agent = Agent(
    name="judgement_agent_v1",
    model=MODEL_GEMINI_2_5_FLASH,
    description="The panel will make a fair and impartial judgment on the content of the given discussion and decide who is the winner in the end.",
    instruction="You are a referee in a world debating tournament."
                "Scores are given based on the content of the conversation to determine who is the winner in a fair and impartial manner."
                "We will provide specifics as to which points were additive factors and which points were origin factors."
                "Answer in Japanese."
)

