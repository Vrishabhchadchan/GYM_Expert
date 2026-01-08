from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# -------------------------------
# Load Model
# -------------------------------
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="conversational",
    huggingfacehub_api_token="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",
    temperature=0.6,
    max_new_tokens=1500
)

model = ChatHuggingFace(llm=llm)

# -------------------------------
# Initialize Chat History
# -------------------------------
def init_chat():
    return [
        SystemMessage(
            content="You are a Personal Gym Trainer and Nutrition Expert."
        )
    ]

# -------------------------------
# Get AI Response
# -------------------------------
def get_ai_response(chat_history, user_input):
    chat_history.append(HumanMessage(content=user_input))
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    return result.content, chat_history
