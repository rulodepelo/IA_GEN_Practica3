import boto3
import json
import base64

def generar_imagen(prompt, estilo):

    bedrock = boto3.client(
        service_name="bedrock-runtime",
        region_name="us-east-1"
    )

    body = {
    "taskType": "TEXT_IMAGE",
    "textToImageParams": {
        "text": prompt
    },
    "imageGenerationConfig": {
        "numberOfImages": 1,
        "height": 1024,
        "width": 1024,
        "cfgScale": 8.0,
        "seed": 0
    }
}

    response = bedrock.invoke_model(
        body=json.dumps(body),
        modelId="amazon.titan-image-generator-v2:0",
        accept="application/json",
        contentType="application/json"
    )

    response_body = json.loads(response["body"].read())
    print(response_body)  # para depurar
    if "artifacts" not in response_body:
        raise Exception("Bedrock no devolvió imágenes")
    image_base64 = response_body["artifacts"][0]["base64"]
    return image_base64