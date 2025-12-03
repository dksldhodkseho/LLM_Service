# 순차적 체인 활용 예시
# pip install langchain langchain-ollama

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="llama3", temperature=0)

chain1 = (
    ChatPromptTemplate.from_template("{city}의 특징을 한 문장으로 설명해줘.")
    | llm
    | StrOutputParser()
)

chain2 = (
    ChatPromptTemplate.from_template("다음 설명을 바탕으로 멋진 여행 슬로건을 하나만 만들어줘:\n\n{explanation}")
    | llm
    | StrOutputParser()
)

full_chain = {"explanation": chain1} | chain2

print("첫번 째 질문에 대한 답변")
middle = chain1.invoke({'city': '제주도'})
print(middle)
print("첫번 째 질문의 답을 활용한 두번 째 질문의 답변")
result = full_chain.invoke({'city': '제주도'})
print(result)