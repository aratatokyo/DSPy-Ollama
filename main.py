def main():
    import dspy
    lm = dspy.LM("ollama_chat/llama3.2:1b", api_base="http://localhost:11434", api_key="")
    dspy.configure(lm=lm)

    qa = dspy.Predict('question: str -> response: str')
    response = qa(question="what are high memory and low memory on linux?")

    print(response.response)

if __name__ == "__main__":
    main()
