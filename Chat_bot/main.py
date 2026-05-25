from click import prompt
from groq import Groq
from decouple import config
from datetime import datetime
import json



def query():
    ask=input("Ask away...")
    ask=ask.capitalize().strip()
    p_time=datetime.now().replace(microsecond=0)
    p_time=p_time.strftime("%Y-%m-%d %H:%M:%S")

    prompt={
        "Prompt":ask,
        "Time":p_time
    }

    if len(ask)<0:
        print("Too short")
    
    else:
        return prompt

def llm(user_prompt):
    client=Groq(
        api_key=config('groq')
    )

    chat_completion=client.chat.completions.create(
        messages=[
            {
                "role":"user",
                "content":user_prompt["Prompt"]
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    
    r=chat_completion.choices[0].message.content
    l_response={
        "Response":r
    }
    return l_response

    
def memory():
    prompt=query()
    answer=llm(prompt)

    try:
        with open("convos.json","r")as file:
            data=json.load(file)
    except (FileExistsError,json.JSONDecodeError):
        data=[]


    data.append([prompt,answer])
    with open("convos.json","w")as file:
        json.dump(data,file,indent=4)
    
memory()