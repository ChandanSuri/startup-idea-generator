import streamlit as st
from backend import generate_idea, generate_name

# Set the page configuration for a better layout and title
st.set_page_config(
    page_title="Startup Idea Generator",
    page_icon="🚀",
    layout="centered"
)

st.title("🚀 Startup Idea Generator")
st.markdown("Power your next big thing with AI. Enter an industry and let's brainstorm!")

# Use a form to group user inputs and the submission button
with st.form(key="user_settings"):
    # User input for Industry
    industry_input = st.text_input(
        "What industry are you interested in?",
        key="industry_input",
        placeholder="e.g., Sustainable Fashion, Pet Tech"
    )

    # Create a two-column view for sliders
    col1, col2 = st.columns(2)
    with col1:
        # Slider for the number of ideas to generate
        num_input = st.slider(
            "Number of ideas",
            min_value=1,
            max_value=10,
            value=3,
            key="num_input"
        )
    with col2:
        # Slider for creativity level (temperature)
        creativity_input = st.slider(
            "Creativity Level",
            min_value=0.1,
            max_value=0.9,
            value=0.5,
            key="creativity_input",
            help="Lower values are more predictable; higher values are more creative."
        )

    # Submit button to start generating ideas
    generate_button = st.form_submit_button("✨ Generate Ideas")

# This block executes only when the 'Generate Ideas' button is clicked
if generate_button:
    # Input validation
    if not industry_input:
        st.error("Industry field cannot be blank.")
    else:
        # Initialize a progress bar for better user experience
        my_bar = st.progress(0.0, text="AI is thinking...")
        st.subheader(f"Startup Ideas for '{industry_input}'")

        # Loop to generate the requested number of ideas
        for i in range(num_input):
            startup_idea = generate_idea(industry_input, creativity_input)
            
            # Stop if there was an error generating an idea
            if "Error:" in startup_idea:
                st.error("Failed to generate ideas. Please check your API key or try again later.")
                break
                
            startup_name = generate_name(startup_idea, creativity_input)

            # Display the results clearly
            st.markdown("---")
            st.markdown(f"#### {startup_name.strip()}")
            st.write(startup_idea.strip())
            
            # Update the progress bar
            my_bar.progress((i + 1) / num_input, text=f"Generated idea {i+1}/{num_input}")
        
        # Add a success indicator if the loop completed without errors
        if "Error:" not in startup_idea:
            st.balloons()