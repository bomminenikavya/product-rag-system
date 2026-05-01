def evaluate_response(response, keywords):
    response=response.lower()
    match=sum(1 for k in keywords if k in response)
    accuracy=match/len(keywords) if keywords else 0
    hallucination=1 if match==0 else 0
    completeness=1 if len(response.split())>20 else 0.5
    return {"accuracy":round(accuracy,2),"hallucination":hallucination,"completeness":completeness}
