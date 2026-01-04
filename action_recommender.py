from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
import os

class ActionRecommender:
    def __init__(self):
        self.llm = None
        api_key = os.environ.get("OPENAI_API_KEY")
        if api_key:
            try:
                self.llm = ChatOpenAI(temperature=0.7, model="gpt-3.5-turbo")
            except Exception as e:
                print(f"Warning: Failed to initialize AI recommender: {e}")

        # Fallback rule-based map
        self.action_map = {
            'Sales': "Increase marketing spend for affected categories and review pricing strategy.",
            'Discount': "Adjust discount strategy to recover volume or improve margins.",
            'Ratings': "Address customer experience issues impacting ratings. Analyze recent negative reviews.",
            'Market Trend Score': "Investigate external market factors. Consider pivoting marketing messaging.",
            'Supply Chain Score': "Investigate supply chain bottlenecks. Contact suppliers to resolve delays."
        }

    def recommend_actions(self, causes):
        """
        Generates recommendations based on identified causes using AI if available, else rule-based.
        """
        if isinstance(causes, str):
            causes = [causes]

        # Use AI if available
        if self.llm:
            try:
                causes_text = "\n".join([f"- {c}" for c in causes])
                prompt = f"""
                Context: You are a senior Business Intelligence Analyst for a retail company.
                Problem: Revenue has deviated due to the following factors:
                {causes_text}
                
                Task: Provide 3-5 specific, actionable, and professional business recommendations to address these issues.
                Format: Return ONLY a bulleted list of actions. Do not include introductory text.
                """
                
                messages = [
                    SystemMessage(content="You are a helpful business assistant."),
                    HumanMessage(content=prompt)
                ]
                
                response = self.llm.invoke(messages)
                # Parse the response into a list
                recommendations = [line.strip().lstrip('- ').strip() for line in response.content.split('\n') if line.strip()]
                return recommendations
            except Exception as e:
                print(f"AI Recommendation failed: {e}. Falling back to rules.")

        # Fallback to rule-based
        recommendations = []
        for cause in causes:
            for key, action in self.action_map.items():
                if key in cause:
                    recommendations.append(action)
                    break
        
        if not recommendations:
            recommendations.append("Conduct a deep dive analysis with the category team.")
            
        return list(set(recommendations))
