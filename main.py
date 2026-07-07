from agent import run_agent




def main():
    print("Hello from enterprizerag!")
    prompt = input("You: ")
    while True:
        prompt = input("You: ")
        if prompt.lower() == "exit":
            return

        response = run_agent(prompt)
        print("Assistant:", response)
    

if __name__ == "__main__":
    main()
