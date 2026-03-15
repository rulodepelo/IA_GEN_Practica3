def contenido_permitido(texto):

    palabras_prohibidas = [
        "violence",
        "weapon",
        "terrorism",
        "hate",
        "porn",
        "explosive"
    ]

    texto = texto.lower()

    for palabra in palabras_prohibidas:
        if palabra in texto:
            return False

    return True