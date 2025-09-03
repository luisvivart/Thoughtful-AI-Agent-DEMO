import os
from typing import List, Tuple
import gradio as gr
from fuzzywuzzy import fuzz
import google.generativeai as genai
from dotenv import load_dotenv
from data_questions import QUESTIONS

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)
    gemini_model = genai.GenerativeModel('gemini-1.5-flash')
else:
    gemini_model = None


def find_best_match(user_msg: str, threshold: int = 80) -> Tuple[bool, str]:
    """
    Returns (is_match, answer). If no match >= threshold, is_match=False.
    """
    best_score = 0
    best_answer = ""

    for entry in QUESTIONS:
        score = fuzz.partial_ratio(user_msg.lower(), entry["question"].lower())
        if score > best_score:
            best_score = score
            best_answer = entry["answer"]

    return (best_score >= threshold, best_answer)



def llm_fallback(user_msg: str, history: List[Tuple[str, str]]) -> str:
    # Google Gemini API
    if not gemini_model: return
    
    try:
        context = "You are a customer support assistant for Thoughtful AI. Be helpful and concise.\n\n"
        
        for user, assistant in history[-3:]:
            context += f"User: {user}\nAssistant: {assistant}\n\n"
        
        context += f"User: {user_msg}\nAssistant:"
        
        response = gemini_model.generate_content(
            context,
            generation_config=genai.types.GenerationConfig(
                temperature=0.3,
                max_output_tokens=300,
            )
        )
    
        return response.text.strip()
        
    except Exception as error:
        print(f"Gemini API error: {error}")
        return "I'm having issues finding an answer for your inquiry right now."

    

def chat(user_msg: str, chat_history: List[Tuple[str, str]]):
    """
    Parameters ---
    user_msg : str
    chat_history : list of (user, assistant) tuples

    Returns  updated chat_history
    """

    is_match, answer = find_best_match(user_msg)

    if is_match:
        assistant_msg = answer
    else:
        assistant_msg = llm_fallback(user_msg, chat_history)

    chat_history.append((user_msg, assistant_msg))
    return chat_history, ""



with gr.Blocks(css=
    """
        .chatbox {background-color:#f5f5f5; border-radius:5px; padding:15px;}
        .user {color:#0b3d91; font-weight:bold;}
        .assistant {color:#444; margin-top:4px;}
    """) as demo:
    gr.Markdown(
        """
        # Thoughtful AI Agent
        """
    )
    chatbot = gr.Chatbot(
        elem_id="chatbot",
        label="Conversation",
        height=500,
        show_copy_button=True,
    )
    msg = gr.Textbox(
        placeholder="Type your questions here…",
        container=False,
        scale=7,
        label="Your message",
    )
    clear = gr.ClearButton([msg, chatbot], value="Clear Conversation")

    msg.submit(chat, [msg, chatbot], [chatbot, msg], queue=False)


demo.queue().launch(
    server_name="0.0.0.0",
    server_port=7860,
    favicon_path=None,
    debug=True,
)
