import json
import boto3
import re

client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

def clean_output(out):
    # remove <reasoning>
    text=re.sub(r"<reasoning>.*?</reasoning>","",out,flags=re.DOTALL)
    return text

def generate_response(ticket,docs):
    prompt=f"""
    You are a support assistant.

    STRICT RULES:
    1. Answer only using provided docs.
    2. Do not hallucinate.
    3. If unsure, then say "This needs human support."

    Ticket:
    {ticket}

    Docs:
    {docs}

    Provide a helpful answer.
    """
    response = client.invoke_model(
        modelId="gpt-oss-120b-1:0",
        body=json.dumps({
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 300,
            "temperature": 0
        })
    )

    result = json.loads(response["body"].read())
    try:
        output_text=result["choices"][0]["message"]["content"]
        output_text=clean_output(output_text)
    except:
        output_text=str(result)
    

    return output_text.strip()
