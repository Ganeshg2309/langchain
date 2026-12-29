# from langchain_core.runnables import RunnableLambda
# greeting=RunnableLambda(lambda name: "hello " + name)
# result=greeting.invoke("ganesh")
# print(result)

from langchain_core.runnables import RunnableLambda
squared=RunnableLambda(lambda number: "squared number is : "+ number**2)
result=squared.invoke(5)
print(result)
