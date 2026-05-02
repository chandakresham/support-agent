import boto3
import json
import re

client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

def classify_ticket(ticket):
    prompt=f"""
    Classify the following customer support ticket into one of the following categories: Billing, Technical Support, Account Management, or General Inquiry.
    
    Ticket:{ticket}

    Return ONLY valid JSON. No explanation.
    {{
        "request_type": "bug | billing | account | fraud | faq | other",
        "product_area":"hackerrank | claude | visa",
        "risk":"low | medium | high"
    }}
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

    raw=response["body"].read()
    result = json.loads(raw)
    output_text = result["choices"][0]["message"]["content"]
    print("RAW LLM OUTPUT:", output_text)
    # extract text
    try:
        output_text = result["choices"][0]["message"]["content"]
    except:
        output_text = str(result)

    print("RAW OUTPUT:", output_text)  # debug

    # ✅ FIXED JSON extraction (non-greedy)
    matches = re.findall(r'\{.*?\}', output_text, re.DOTALL)

    data = {}

    for m in matches:
        try:
            data = json.loads(m)
            break  # take first valid JSON
        except:
            continue

    # fallback
    if not data:
        data = {}

    return {
        "request_type": data.get("request_type", "other"),
        "product_area": data.get("product_area", "unknown"),
        "risk": data.get("risk", "high")
    }
  
