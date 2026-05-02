import pandas as pd
from agent.classifier  import classify_ticket
from agent.retriever import load_corpus,retrieve_docs
from agent.decision import decide_action
from agent.responder import generate_response
from utils import escalation_message,map_product_area,clean_text
import boto3

def process_ticket(ticket):
    classification=classify_ticket(ticket)

    decision=decide_action(classification)

    if decision=="escalate":
        return classification,decision,escalation_message()

    docs=retrieve_docs(ticket)

    response=generate_response(ticket,docs)

    return classification,decision,response

# driver code
if __name__=="__main__":
    df=pd.read_csv("data/support_tickets.csv")
    load_corpus("data")
    results=[]
    ticket_column=df.columns[0]
    with open("log.txt", "w", encoding="utf-8") as log:
        for _, row in df.iterrows():

            ticket=clean_text(row[ticket_column])
            classification,decision,response=process_ticket(ticket)
            ticket=clean_text(ticket)

            results.append({
            "Issue":ticket,
            "Subject":row.get("Subject",""),
            "Company":classification.get("product_area",None),
            "Response":response,
            "Product Area":map_product_area(classification.get("product_area")),
            "Status":"Escalated"if decision=="escalated" else "Replied",
            "Request Type":classification.get("request_type","other")              
            })
    
            log.write(f"\nTicket: {ticket}\n")
            log.write(f"Classification: {classification}\n")
            log.write(f"Decision: {decision}\n")
            log.write(f"Response: {response}\n")
            log.write("="*50 + "\n")
    # for _,row in df.iterrows():
    #     ticket=clean_text(row[ticket_column])
    #     classification,decision,response=process_ticket(ticket)
    #     ticket=clean_text(ticket)
    #     results.append({
    #         "Issue":ticket,
    #         "Subject":row.get("Subject",""),
    #         "Company":classification.get("product_area",None),
    #         "Response":response,
    #         "Product Area":map_product_area(classification.get("product_area")),
    #         "Status":"Escalated"if decision=="escalated" else "Replied",
    #         "Request Type":classification.get("request_type","other")              
    #     })
    
    out=pd.DataFrame(results)
    out.to_csv("output.csv",index=False,encoding="utf-8-sig")
    print("Processing Completed! Check the output.csv file.")



