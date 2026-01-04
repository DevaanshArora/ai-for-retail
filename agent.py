try:
    from langchain_experimental.agents import create_pandas_dataframe_agent
    from langchain_openai import ChatOpenAI
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False

import os

class LangChainAgent:
    def __init__(self, data):
        self.data = data
        self.agent = None
        if LANGCHAIN_AVAILABLE:
            self._initialize_agent()

    def _initialize_agent(self):
        """
        Initializes the Pandas DataFrame agent.
        Note: Requires OPENAI_API_KEY environment variable to be set.
        """
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            print("Warning: OPENAI_API_KEY not found. LangChain agent will not function correctly.")
            return

        try:
            llm = ChatOpenAI(temperature=0, model="gpt-3.5-turbo")
            
            self.agent = create_pandas_dataframe_agent(
                llm,
                self.data,
                verbose=True,
                agent_type="openai-functions",
                allow_dangerous_code=True
            )
        except Exception as e:
            print(f"Failed to initialize agent: {e}")

    def query(self, question):
        """
        Queries the dataframe using natural language.
        """
        if not LANGCHAIN_AVAILABLE:
            return "LangChain libraries not installed. Please install langchain-experimental and langchain-openai."
            
        if not self.agent:
            return "Agent not initialized. Please set OPENAI_API_KEY."
            
        try:
            response = self.agent.invoke(question)
            return response['output']
        except Exception as e:
            return f"Error processing query: {str(e)}"


