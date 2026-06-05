from LLM.llm import llm
from langchain_core.prompts import ChatPromptTemplate



def alert_agent(
    analysis
):
    
    prompt = ChatPromptTemplate.from_template(
"""
You are a traffic police alert system.

There are ONLY 3 lanes:
Lane 1
Lane 2
Lane 3

Never mention any other lane.

Traffic Analysis:

{analysis}

Generate:

Priority: NORMAL / WARNING / CRITICAL

Police Alert:

Rules:
- Plain text only
- No markdown
- No ** symbols
- No bullet points
- Maximum 30 words
"""
)



    chain = prompt | llm


    res = chain.invoke({
        "analysis": analysis
    })

    return res.content.strip()


