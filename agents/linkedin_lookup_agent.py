import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
#from langchain.tools import Tool
#from langchain.agents import Tool
from langchain.tools import Tool
from langchain.agents import (
    AgentExecutor,
    create_react_agent
)
from langchain import hub
from tools.tools import get_profile_url_travily

load_dotenv()

def lookup(name:str) -> str:
    llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")
    template = """given the full name {name_of_person} I want you to get in the link to their linkedin profile page. Your answer should contain only URL"""
    prompttemplate = PromptTemplate(template=template,input_variables=["name_of_person"])
    tools_for_agents = [Tool(name="get_profile_url_travily", func=get_profile_url_travily, description="Get the LinkedIn profile URL for a given name")]


    react_prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(llm=llm,prompt=react_prompt,tools=tools_for_agents)
    agent_executor= AgentExecutor(agent=agent,tools=tools_for_agents,verbose=True)

    # results = agent_executor.invoke( input= prompttemplate.format_prompt(name_of_person=name))
    results = agent_executor.invoke({ "input": prompttemplate.format(name_of_person=name) })
    linked_profile_url = results["output"]
    return linked_profile_url

if __name__ == "__main__":
    linkedin_url = lookup(name="Eden Marco")
    print(linkedin_url)
