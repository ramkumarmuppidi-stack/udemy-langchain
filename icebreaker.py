from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser 
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_community.chat_models import ChatOCIGenAI
from dotenv import load_dotenv
import os
from third_parties.linkedin import scrape_linkedin_profile
from agents.linkedin_lookup_agent import lookup

information = """"""

def ice_break_with(name: str) -> str:
    linkin_username = lookup    (name=name)
    linkedin_data = scrape_linkedin_profile(linkedin_profile_url=linkin_username)

    summary_template = """ given LinkedIN information {information} about a person I want you to create
        1. short summary
        2. two interesting facts about them 
        """
    summary_prompt_template = PromptTemplate(input_variables=["information"],template=summary_template)

    llm = ChatOpenAI(temperature=0,model="gpt-3.5-turbo")
    linkedinData = scrape_linkedin_profile(linkedin_profile_url="https://www.linkedin.com/in/ram-muppidi-5008328/",mock=True)
    chain = summary_prompt_template | llm 
    res = chain.invoke(input={"information": linkedin_data })
    print(res)


if __name__ == '__main__':
    load_dotenv()
    print("hello langchain !")
    ice_break_with(name="Eden Marco")
