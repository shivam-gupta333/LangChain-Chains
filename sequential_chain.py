from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-120b")

prompt1 = PromptTemplate(
    input_variables=["topic"],
    template="write a detailed description of {topic}"
)

prompt2 = PromptTemplate(
    input_variables=["description"],
    template="write 5 line summary of {description}"
)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

response = chain.invoke({"topic": "AI"})
print(response)

chain.get_graph().print_ascii()
