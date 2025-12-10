from llm_client import get_answer

if __name__ == "__main__":
    while True:
        q = input("Ask something (or 'exit'): ")
        if q.lower() == "exit":
            break
        print(get_answer(q))
