import json

details={
    "Name":"Lawrence Kamande",
    "Age":"21",
    "Course":"Statistics and Programming"
}

with open("convos.json","w")as file:
    json.dump(details,file,indent=4)


with open("convos.json","r")as file:
    data=json.load(file)

while True:
    ask=input("Choose an option 1:Teach 2: Ask \n")

    if ask=="1":
        key=input("Topic\n").capitalize().strip()
        value=input("Answer \n").capitalize().strip()

        data[key]=value
        with open("convos.json","w")as file:
            json.dump(data,file,indent=4)
    
    elif ask =="2":
        while True:
            query=input("Ask away... \n")
            query=query.capitalize().strip()

            if len(query)>0:
                if query in data:
                    print(data[query])
                break
            else:
                print("Too short\n")   
    
    break