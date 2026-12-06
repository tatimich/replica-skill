# Requisitos definidos pela usuária (06/12/2026)

Registro fiel do pedido, para orientar as próximas etapas. Nada aqui foi implementado ainda,
salvo onde indicado.

## 1. Fontes oficiais por tipo de ato

- **Leis, decretos e medidas provisórias:** buscar no **Planalto** (fonte oficial do texto, inclusive
  o texto compilado/atualizado), não apenas no D.O.U.
- **Portarias, resoluções, editais e demais atos publicados no dia a dia:** D.O.U. continua sendo
  fonte, mas o Monitor da Educação é só referência de método (ele é um orientador de publicações
  diárias), não o modelo do sistema.
- **MEC:** localizar o repositório oficial de atos normativos do MEC.
- **CNE:** usar as páginas oficiais com os PDFs de **pareceres e resoluções**.
- Verificar se há **API** oficial para cada fonte; se não houver, acesso direto às páginas oficiais.
- Não restringir à educação quando a norma for de interesse (a usuária vai definir o escopo final).

## 2. Revogações e alterações automáticas

- O sistema deve **ler o texto** de cada ato e identificar quando ele **revoga** (ou altera) outro ato.
- No ato que revoga: informar "revoga a Portaria tal".
- No ato revogado: informar "revogado(a) pela Portaria tal" e marcar a situação como revogado.
- Valer para qualquer tipo de ato, em cadeia ("e assim sucessivamente").
- Já existe: a estrutura de relações revoga/altera com link nos dois sentidos (cadastro manual).
  Falta: a leitura automática do texto.

## 3. PDFs no formato oficial com o timbrado

- Os PDFs oficiais (ex.: pareceres e resoluções do CNE) devem ser entregues **no formato oficial**
  e **com o timbrado definido pela usuária** (hoje: Esmeraldo Malheiros Advocacia, igual ao Monitor).
- Já existe: PDF e Word gerados a partir do texto, com o timbrado. Falta: aplicar o timbrado sobre
  o PDF original da fonte.

## 4. Engenharia reversa

- A usuária pediu que o funcionamento dos sistemas de referência seja esmiuçado (de onde vêm os
  atos, como são atualizados), antes de definir a arquitetura das fontes.

## Pendente com a usuária

- Informações adicionais que ela está levantando (repositórios do MEC e outras fontes).
- Escopo final de órgãos e tipos de ato.

## Fontes avaliadas (06/12/2026, a partir deste ambiente de nuvem)

| fonte | resultado | uso proposto |
| --- | --- | --- |
| Senado, Dados Abertos Legislativos (`legis.senado.leg.br/dadosabertos/legislacao`) | **API oficial funcionando.** Lista por tipo/ano/número, ementa, publicação no D.O.U., texto (RTF) e **"vides": normas posteriores que alteram ou revogam, por dispositivo** | Leis, decretos, MPs: metadados, texto e revogações estruturadas |
| `normas.leg.br` (link oficial devolvido pela API do Senado, por URN LexML) | responde | Link permanente do ato |
| Planalto (`planalto.gov.br`) | sem resposta daqui (provável bloqueio de acesso fora do Brasil) | Texto compilado; testar na máquina da usuária |
| D.O.U. (`in.gov.br`) | "página não encontrada" para qualquer endereço daqui | Portarias, resoluções, editais; rodar na máquina da usuária |
| gov.br (MEC/CNE) | HTTP 429 (limite de acessos) | Páginas do CNE com PDFs; testar com calma na máquina da usuária |
| `portal.mec.gov.br`, `normativasconselhos.mec.gov.br` | sem resposta daqui | Verificar na máquina da usuária |
| LexML (busca SRU) | respondeu uma vez; depois, verificação anti-robô | Não usar como fonte principal |

Engenharia reversa da ABMES (indício, não confirmado): os arquivos ficam no próprio servidor
(`abmes.org.br/arquivos/legislacoes/...-AAAA-MM-DD-hash.pdf`, com a data de envio no nome) e a
relação "Revoga:" aparece como vínculo entre fichas, o que indica curadoria por equipe (cadastro e
upload), não coleta automática.
