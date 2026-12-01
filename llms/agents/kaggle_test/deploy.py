import vertexai
from vertexai import agent_engines
from agent import agent  # Import the agent instance from agent.py
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Vertex AI
PROJECT_ID = "Put your project here"
LOCATION = "us-central1"
STAGING_BUCKET = "Put your staging bucket here"

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION,
    staging_bucket=STAGING_BUCKET
)

def deploy_agent():
    print(f"Deploying agent '{agent.name}' to Vertex AI Agent Engine...")
    
    try:
        remote_agent = agent_engines.create(
            agent_engine=agent,
            requirements=[
                "google-adk",
                "google-genai",
                "python-dotenv"
            ],
            display_name="Kaggle Research Agent",
            description="A research agent for Kaggle tasks deployed via ADK",
        )
        
        print("\nDeployment successful!")
        print(f"Agent Resource Name: {remote_agent.resource_name}")
        print("\nYou can now query your agent using:")
        print(f"remote_agent = agent_engines.get('{remote_agent.resource_name}')")
        print("response = remote_agent.query(input='Your question here')")
        
    except Exception as e:
        print(f"Deployment failed: {e}")

if __name__ == "__main__":
    deploy_agent()
