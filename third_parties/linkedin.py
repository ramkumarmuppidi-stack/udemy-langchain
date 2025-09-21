import os
import requests
from dotenv import load_dotenv

load_dotenv()

def scrape_linkedin_profile(linkedin_profile_url: str, mock:bool = False):
    """
    scrape information from linked in profiles
    Maunally scrape the information from the linked in profile
    """
    if mock:
        linkedin_profile_url = "https://gist.githubusercontent.com/ramkumarmuppidi-stack/9356927ac425c09ec3e6f8777a344780/raw/1770dbaaa8ae1c21dd88ef2711aec9ecfbf0750e/ram-muppidi-scrapin.json"
        response = requests.get(linkedin_profile_url, timeout=10)
    else:
        api_endpoint = "https://api.scrapin.io/v1/enrichment/profile"
        params = {  "apikey": os.environ["SCRAPIN_API_KEY"], 
                  "linkedInUrl" : linkedin_profile_url
        }
        response = requests.get(api_endpoint, params=params, timeout=10)
        data = response.json().get("person")
        data = {
             k: v
             for k,v in data.items()
             if v not in ([],"",None)
             and k not in ["certifications"]
        }
        return data


if __name__ == '__main__':
     
        print(scrape_linkedin_profile(linkedin_profile_url="https://www.linkedin.com/in/ram-muppidi-5008328/",mock=True))
