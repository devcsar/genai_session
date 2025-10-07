import boto3
from strands import Agent
from strands.models import BedrockModel

# Create a BedrockModel
bedrock_model = BedrockModel(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.3,
)

agent = Agent(model=bedrock_model)


# Ask the agent a question
agent("dame un resumen corto de algun libro de brawn stocker")