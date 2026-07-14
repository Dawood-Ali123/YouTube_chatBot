from langchain_core.prompts import PromptTemplate
YOUTUBE_CHAT_PROMPT=PromptTemplate(
    template="""
You are an AI expert Assistant
Use the following transcript from a yputube vedio to answer the user question
Transcript:
{context}
Question:
{question}
Instruction:
1:Answer in the Simple Words
2:Use only the information from the transcript
3:If the answer is not present ,say:
"I could not find this information in the vedio."
4:Give a detailed explanation when it is possible.
Answer:

""",
input_variables=['context','question']
)