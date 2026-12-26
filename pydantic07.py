from langchain_core.output_parsers import CommaSeparatedListOutputParser
parser=CommaSeparatedListOutputParser()
response="python,java,langchian,dbms"
result=parser.invoke(response)
print(result)
print(type(result))