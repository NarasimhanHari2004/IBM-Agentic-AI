from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
 
llm = ChatOllama(
    model="qwen2.5:3b"
    # temperature=0
)
 
parser = JsonOutputParser()
 
prompt = PromptTemplate(
    template="""
Generate details of an employee.
 
{format_instructions}
""",
    input_variables=[],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)
 
chain = prompt | llm | parser
 
result = chain.invoke({})
 
# Step 6: Print the Parsed Output
print(result)
 