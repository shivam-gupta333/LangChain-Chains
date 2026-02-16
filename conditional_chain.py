from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-120b")

parser = StrOutputParser()

class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(description="The feedback of the user")

classifier_parser = PydanticOutputParser(pydantic_object=Feedback)

classifier_prompt = PromptTemplate(
    input_variables=["feedback"],
    partial_variables={"format_instructions":classifier_parser.get_format_instructions()},
    template="classify the sentiment of the user into positive or negative for the following feedback {feedback}. \n {format_instructions}."
)

classifier_chain = classifier_prompt | model | classifier_parser

positive_response_prompt = PromptTemplate(
    input_variables=["feedback"],
    template="write a positive feedback response to the user for the following feedback {feedback}."
)

negative_response_prompt = PromptTemplate(
    input_variables=["feedback"],
    template="write a negative feedback response to the user for the following feedback {feedback}."
)


conditional_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", positive_response_prompt | model | parser),
    (lambda x: x.sentiment == "negative", negative_response_prompt | model | parser),
    RunnableLambda(lambda x: "Thank you for your feedback")
)

chain = classifier_chain | conditional_chain

response = chain.invoke({"feedback": "the product is good"})
print(response)

chain.get_graph().print_ascii()