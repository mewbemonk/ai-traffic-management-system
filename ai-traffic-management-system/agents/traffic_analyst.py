from LLM.llm import llm
from langchain_core.prompts import ChatPromptTemplate




def traffic_analyst(lane_1,lane_2,lane_3):
    prompt = ChatPromptTemplate.from_template(
        """
    You are a traffic analyst.

    Traffic Data:

    Lane 1 Vehicles: {lane_1}
    Lane 2 Vehicles: {lane_2}
    Lane 3 Vehicles: {lane_3}

    Analyze traffic density.

    Return:
    - Most congested lane
    - Least congested lane
    - Overall traffic status

    Keep response under 50 words.
    """
    )



    chain = prompt | llm


    res = chain.invoke({
        "lane_1": lane_1,
        "lane_2": lane_2,
        "lane_3": lane_3
    })


    return res.content.strip()