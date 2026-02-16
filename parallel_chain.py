from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableParallel

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-120b")

prompt1 = PromptTemplate(
    input_variables=["topic"],
    template="Generate a short and concise description of {topic}"
)

prompt2 = PromptTemplate(
    input_variables=["topic"],
    template="Generate 5 quiz questions about {topic}"
)

prompt3 = PromptTemplate(
    input_variables=["description", "quiz_questions"],
    template="Merge the description and questions into a single string.\n note-> {description} \n quiz questions-> {quiz_questions}"
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    "description": prompt1 | model | parser,
    "questions": prompt2 | model | parser
})

merge_chain = prompt3 | model | parser

chain = parallel_chain | merge_chain

response = chain.invoke({"topic": "AI"})
print(response)

chain.get_graph().print_ascii()