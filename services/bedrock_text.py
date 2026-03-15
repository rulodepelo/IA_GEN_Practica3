import boto3
import json

def editar_texto(texto, accion):

    bedrock = boto3.client(
        service_name="bedrock-runtime",
        region_name="us-east-1"
    )

    instrucciones = {
        "Resumir": "Resume el siguiente texto:",
        "Expandir": "Expande las ideas del siguiente texto:",
        "Corregir gramática": "Corrige la gramática y mejora el estilo del siguiente texto:",
        "Reescribir profesionalmente": "Reescribe el siguiente texto con tono profesional:",
        "Generar variaciones": "Genera tres variaciones del siguiente texto:"
    }

    prompt = f"{instrucciones[accion]}\n\n{texto}"

    body = {
    "anthropic_version": "bedrock-2023-05-31",
    "max_tokens": 1000,
    "temperature": 0.5,
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
        ]
    }

    response = bedrock.invoke_model(
        modelId="anthropic.claude-3-haiku-20240307-v1:0",
        body=json.dumps(body),
        accept="application/json",
        contentType="application/json"
    )

    response_body = json.loads(response["body"].read())

    return response_body["content"][0]["text"]