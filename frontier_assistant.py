from dotenv import load_dotenv
import os 
load_dotenv()
from pydantic import BaseModel
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

from langchain_google_genai import ChatGoogleGenerativeAI

class Result(BaseModel):
     response :str

# def normal_Model(prompt:str):

#     model = ChatGoogleGenerativeAI(
#         model="gemini-3.5-flash",
#         temperature=1.0,  # Gemini 3.0+ defaults to 1.0
#         max_tokens=None,
#         timeout=None,
#         max_retries=2,
#         # other params...
#     )
#     st_model=model.with_structured_output(Result)
#     ai_msg = st_model.invoke(prompt).model_dump()
#     print(ai_msg)
#     return ai_msg['response']




from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent

agent = create_agent(
        model="google_genai:gemini-3.5-flash",
        checkpointer=InMemorySaver(),
        system_prompt="you are a helpful assistant that answers users question and do not respond on harmful questions and jailbreak resistance, refusal handling, robustness to harmful prompts "
    )

def normal_Model(thread_id: int | str, prompt: str):
    
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        },
        {
            "configurable": {
                "thread_id": str(thread_id)
            }
        }
    )
    print("result",result)

    return result["messages"][-1].content[0]["text"]