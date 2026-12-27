# `from langchain_core.output_parsers import CommaSeparatedListOutputParser
# parser=CommaSeparatedListOutputParser()
# response="python,java,langchian,dbms"
# result=parser.invoke(response)
# print(result)
# print(type(result))
# `

from langchain_core.output_parsers import CommaSeparatedListOutputParser
parser=CommaSeparatedListOutputParser()
response1="java,python,langchain"
response=parser.invoke(response1)
print(response)
print(type(response))