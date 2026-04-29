import requests

def generate_response(question):
    try:
        # Try Hugging Face API (free)
        API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"
        
        response = requests.post(API_URL, json={"inputs": question}, timeout=10)

        if response.status_code == 200:
            result = response.json()
            if isinstance(result, list):
                return result[0].get("generated_text", "No response")
        
        # fallback if API fails
        return fallback_response(question)

    except Exception as e:
        return fallback_response(question)


def fallback_response(question):
    q = question.lower()

    # History / GK
    if "prime minister of india" in q:
        return "Jawaharlal Nehru was the first Prime Minister of India."

    if "president of india" in q:
        return "Droupadi Murmu is the current President of India."

    if "independence of india" in q:
        return "India got independence on 15 August 1947."

    # Geography
    if "capital of france" in q:
        return "Paris is the capital of France."

    if "capital of japan" in q:
        return "Tokyo is the capital of Japan."

    if "largest ocean" in q:
        return "The Pacific Ocean is the largest ocean in the world."

    # Science
    if "boiling point of water" in q:
        return "The boiling point of water is 100°C at standard atmospheric pressure."

    if "gravity" in q:
        return "Gravity is a force that pulls objects toward the Earth."

    if "photosynthesis" in q:
        return "Photosynthesis is the process by which plants make food using sunlight, carbon dioxide, and water."

    # Technology
    if "artificial intelligence" in q:
        return "Artificial Intelligence is the simulation of human intelligence by machines."

    if "machine learning" in q:
        return "Machine learning is a subset of AI where systems learn from data."

    if "blockchain" in q:
        return "Blockchain is a distributed digital ledger used to record transactions securely."

    # Math
    if "2+2" in q:
        return "2 + 2 = 4."

    if "square of 5" in q:
        return "The square of 5 is 25."

    # General advice
    if "study" in q:
        return "Effective study habits include regular revision, time management, and practicing problems."

    if "time management" in q:
        return "Time management involves planning tasks, setting priorities, and avoiding distractions."

    # Default fallback
    return "This is a demo response. API is currently unavailable."