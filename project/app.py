from project.main_agent import run_agent

def simple_cli_demo() -> None:
    text = input("Enter message: ")
    print(run_agent(text))

if __name__ == "__main__":
    simple_cli_demo()
