# 병렬 체인 활용 예시
# pip install langchain langchain-ollama

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

llm = ChatOllama(model="llama3", temperature=0)

pros_chain = (
    ChatPromptTemplate.from_template("{product}의 장점을 3가지 요약해줘.")
    | llm
    | StrOutputParser()
)

cons_chain = (
    ChatPromptTemplate.from_template("{product}의 단점을 3가지 요약해줘")
    | llm
    | StrOutputParser()
)

combined_chain = RunnableParallel(pros=pros_chain, cons=cons_chain)
result = combined_chain.invoke({"product": "아이폰15"})

print("장점: ", result["pros"])
print("단점: ", result["cons"])