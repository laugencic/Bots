import sqlite3
from decouple import config
from groq import Groq
import datetime


def query():
    while True:
        ask=input("Ask away...")
        ask=ask.capitalize().strip()

        if len(ask)<0:
            print("You need to ask something")
        
        else:
            break
    return ask

def llm(prompt):
    client = Groq(
    api_key=config('groq'),)

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content":prompt,
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content


def search():
    prompt=query()
    with sqlite3.connect("convos.db")as conn:
        cursor=conn.cursor()

        cursor.execute("SELECT * FROM CONVOS where prompt LIKE ? OR response LIKE ?",
                            (f'%{prompt}%',f'%{prompt}%'))
        
        results=cursor.fetchall()

        if results:
            for i in results:
                id,prompt,response,date=i

                print("Prompt:",prompt)                
                print("Response",response)
                print("Time",date)
        
        else:
            response=llm(prompt)
search()



def memory():
    question=query()
    response=llm(question)
    ptime=datetime.datetime.now().isoformat()

    with sqlite3.connect("convos.db")as conn:
        cursor=conn.cursor()

        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS CONVOS(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           prompt TEXT NOT NULL,
                           response TEXT NOT NULL,
                           time TIMESTAMP
                       )
                       """)
        
        cursor.execute("INSERT INTO CONVOS(prompt,response,time) VALUES(?,?,?)",
                       (question,response,ptime))
        
        conn.commit()

memory()