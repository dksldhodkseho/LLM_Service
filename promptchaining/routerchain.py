# 라우터 체인 활용 예시
# pip install langchain langchain-ollama

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch

llm = ChatOllama(model="llama3", temperature=0)

classifier_chain = (
    ChatPromptTemplate.from_template(
        """다음 텍스트가 '수학(MATH)' 문제인지 '영어(ENG)' 질문인지 분류해. 
        단어 하나만 출력해: MATH 또는 ENG.
        입력: {input}"""
    )
    | llm
    | StrOutputParser()    
)

math_chain = ChatPromptTemplate.from_template("다음 수학 문제를 풀이 과정과 함께 풀어줘: {input}") | llm | StrOutputParser()
eng_chain = ChatPromptTemplate.from_template("다음 문장을 한국어로 번역해줘: {input}") | llm | StrOutputParser()
general_chain = ChatPromptTemplate.from_template("간단히 답변해줘: {input}") | llm | StrOutputParser()

branch = RunnableBranch(
    (lambda x : "MATH" in x["topic"], math_chain),
    (lambda x : "ENG" in x["topic"], eng_chain),
    general_chain
)

full_chain = (
    {"topic": classifier_chain, "input": lambda x : x["input"]} | branch
)

# 수학 문제 풀이
print(full_chain.invoke({"input": "x + 5 = 10일 때 x의 값은?"}))

# 영어 번역
print(full_chain.invoke({"input": "Hello, how are you?"}))