from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGroq(model_name="openai/gpt-oss-120b")

parser = StrOutputParser()

prompt = PromptTemplate(
    input_variables=["topic"],
    template="Generate five line facts about {topic}."
)

chain = prompt | model | parser
response = chain.invoke({"topic": "AI"})
print(response)

chain.get_graph().print_ascii()
