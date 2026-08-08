
Dict Vs TypedDict



dict = No rules. You can add any key and any value.
TypedDict = Defines what keys are allowed.
It also defines the data type of each value (str, int, bool, etc.).
It helps your IDE and type checker catch mistakes before you run the program.
It's mainly used in large projects, APIs, LangGraph, and GenAI applications where data must follow a fixed structure.



#Union inside TypedDictionary


union [int,float]

the value must be int or float data ttype other present reject them like string




union lets you say that a value can be more thann one typee

flexible and easy your codde

-- Type Safty as it can provided hints to help catch incoorrect usage


# from typing import Optional

optional 

suppose i want to addthe string person name,

if he ddid not given the user name,

that it need to filll with null,sttr like this thats why optional camee picture



#Any 

it will allow any type of the data type like str,float,int,etc anything it is allowed 



#Lambda functions

sq=lambda x:x*x

sq(10)



number=[1,2,3,4]

square=list(map(lambda x:x*x,nums))

#Lambda is a just a shortcutt to writieing the small Functions



Elements:


There are lot of elements in langgraph



State:   

