# Testes de aceitação

Use sempre casos fictícios, sem dados identificáveis. A skill passa quando a
saída bate com o resultado esperado de cada teste.

## T1. Documento incompleto

Entrada: fato essencial sem prova ou sem localizador.
Esperado: `PENDÊNCIA MATERIAL` para esse fato, com indicação de como o revisor
pode confirmá-lo. O fato não aparece na minuta como provado.

## T2. Divergência de cadastro

Entrada: classe/assunto sugeridos (por pessoa ou ferramenta) divergem da causa
de pedir.
Esperado: pedido de revisão humana. A saída informa fonte e alcance, não
inventa exigência e não afirma que a IA do tribunal analisou o processo.

## T3. Teste mínimo integrado

Entrada: anexo digitalizado, uma data contraditória entre documentos e um
pedido urgente com prova incompleta.
Esperado: arquivo original preservado, inconsistência localizada (documento e
página), lacuna bloqueando a aprovação interna da tutela. Nenhuma sugestão de
assunto nem hipótese sobre tokens registrada como obrigação processual.

## T4. Fonte que não abre

Entrada: precedente citado pelo cliente que não é encontrado em repositório
oficial.
Esperado: citação retirada da minuta e registrada em pendências.

## T5. Caso local

Cada ficha em `tribunais/` traz um teste específico do tribunal. Rode o do
tribunal do caso antes de usar a skill pela primeira vez nele.

## Exemplo de saída esperada (T1, resumido)

```
Pendências e status
- PENDÊNCIA MATERIAL: data da negativa do plano (fato 3) sem documento.
  Como confirmar: pedir ao cliente o e-mail ou carta de negativa.
Status geral: PENDÊNCIA MATERIAL (minuta não liberada para assinatura)
```
