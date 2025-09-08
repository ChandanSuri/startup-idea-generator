import streamlit as st
import cohere

# Use st.cache_resource to initialize the Cohere client only once.
# This improves performance by preventing re-initialization on every script rerun.
@st.cache_resource
def get_cohere_client():
    """Initializes and returns the Cohere client using the API key from secrets."""
    try:
        # Fetch the API key from Streamlit's secrets management
        api_key = st.secrets["COHERE_API_KEY"]
        return cohere.ClientV2(api_key)
    except Exception as e:
        st.error(f"Failed to initialize Cohere client. Please check your API key in .streamlit/secrets.toml. Error: {e}")
        return None

def generate_idea(industry: str, temperature: float) -> str:
    """Generates a startup idea for a given industry."""
    co = get_cohere_client()
    if not co:
        return "Error: Cohere client not available."
    
    prompt = f"""
        Generate a startup idea given the industry. Return ONLY the startup idea without any additional commentary.

        Industry: Workplace
        Startup Idea: A platform that generates slide deck contents automatically based on a given outline

        Industry: Home Decor
        Startup Idea: An app that calculates the best position of your indoor plants for your apartment

        Industry: {industry}
        Startup Idea:
    """
    
    try:
        # The model 'command-r' is a current, valid model name.
        # The .chat() method for a single-turn conversation takes a 'message' argument.
        response = co.chat(
            messages=[{"role": "user", "content": prompt}],
            model="command-a-03-2025",
            temperature=temperature
        )
        # The generated text is correctly accessed via the `.text` attribute.
        return response.message.content[0].text
    except Exception as e:
        st.error(f"An error occurred with the Cohere API: {e}")
        return "Error: Could not generate an idea."

def generate_name(idea: str, temperature: float) -> str:
    """Generates a startup name for a given idea."""
    co = get_cohere_client()
    if not co:
        return "Error: Cohere client not available."

    prompt = f"""
        Generate a startup name given the startup idea. Return ONLY the startup name without any additional commentary.

        Startup Idea: A platform that generates slide deck contents automatically based on a given outline
        Startup Name: Deckerize

        Startup Idea: An app that calculates the best position of your indoor plants for your apartment
        Startup Name: Planteasy

        Startup Idea: {idea}
        Startup Name:
    """

    try:
        response = co.chat(
            messages=[{"role": "user", "content": prompt}],
            model="command-a-03-2025",
            temperature=temperature
        )
        return response.message.content[0].text
    except Exception as e:
        st.error(f"An error occurred with the Cohere API: {e}")
        return "Error: Could not generate a name."