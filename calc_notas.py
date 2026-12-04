def calcular_situacao(nota1, nota2, nota3, trab_final):

    notas = [nota1, nota2, nota3, trab_final]

    if any(nota is None for nota in notas):
        return None, "Cursando"

    media = (nota1 + nota2 + nota3 + (trab_final * 2)) / 5

    if media >= 7:
        return media, "Aprovado"

    return media, "Reprovado"