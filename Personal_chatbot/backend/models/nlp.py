from transformers import pipeline

# Load model once when server starts
chatbot_pipeline = pipeline("text-generation", model="distilgpt2")

def chat_with_ibm(user_input: str) -> str:
    """
    Simulate IBM finance chatbot with Hugging Face model.
    Replace with real IBM/HF finance model if available.
    """
    try:
        response = chatbot_pipeline(user_input, max_length=100, num_return_sequences=1)
        return response[0]["generated_text"]
    except Exception as e:
        return f"⚠️ Model error: {str(e)}"
