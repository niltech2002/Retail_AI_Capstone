from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
 
from services.ai_service import llm
from rag.retriever import retriever
 
 
prompt = ChatPromptTemplate.from_template("""
You are an AI Retail Shopping Assistant.
 
Use ONLY the context below to answer the user's question.
 
If the answer is not present in the context, reply:
"I couldn't find that information in the knowledge base."
 
Context:
{context}
 
Question:
{question}
 
Answer:
""")
 
 
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)
 
 
def get_rag_response(question: str):
 
    docs = retriever.invoke(question)
 
    context = format_docs(docs)
 
    chain = (
        prompt
        | llm
        | StrOutputParser()
    )
 
    return chain.invoke(
        {
            "context": context,
            "question": question
        }
    )