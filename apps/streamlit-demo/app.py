import streamlit as st

def process_topic(topic):
    return f"Processing: {topic}"

def main():
    st.title("Topic Processor")

    topic = st.text_input("Enter a topic")

    if st.button("Generate"):
        if topic:
            result = process_topic(topic)
            st.write(result)
        else:
            st.warning("Please enter a topic.")

if __name__ == "__main__":
    main()
