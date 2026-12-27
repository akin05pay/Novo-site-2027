# Novo-site-2027
## Akin
Site estático. Use python3 -m http.server 8000 na raiz para testar.
O gráfico é uma simulação determinística. As teses são hipóteses de trabalho.
As cores foram estimadas a partir dos avatares @akin.tec e @agroderiv. Foto agrícola do Unsplash (photo-1500382017468-9049fed747ef).

A tabela akin_2027_press usa RLS. A chave publicável no cliente permite a leitura dos registros publicados. Mantenha apenas conteúdo público nessa tabela. A migração inicial já foi aplicada. Em caso de falha de rede o HTML contém duas referências estáticas, que também devem ser revisadas ao retirar uma notícia.

## Diretriz editorial da AKIN S.A.
Segundo a administração, a AKIN deixou de atuar como prestadora de serviços de ativos virtuais. Não apresentar PSAV ou SPSAV como enquadramento atual, nem atribuir à companhia custódia ou intermediação de ativos virtuais. Preservar documentos históricos com data e contexto. Verificar a entidade e o escopo de qualquer atividade regulada antes de anunciá-la. Publicar somente versões aprovadas de políticas destinadas ao público.

## akin.fund
Inglês em index.html e português em pt.html. A raiz usa o país estimado pela Vercel e respeita akin_lang. /en.html força a versão inglesa. A seção de governança contém resumos públicos. Vercel Web Analytics carrega após escolha afirmativa em akin_metrics. Preferências expiram em 180 dias.

## Publicação dos PDFs
Os oito PDFs bilíngues em /policies/ são minutas sem assinatura e sem vigência. São distribuídos na Vercel separadamente do código público. Antes de cada publicação, incluir na raiz do pacote a pasta policies com os oito arquivos indicados nos links das páginas. Não substituir por originais assinados. A loja oficial possui um link alternativo no cartão AgroDeri Store.

## AKIN Insights
Para rascunhos locais, use editorial/drafts/ (ignorado pelo Git) e mantenha o conteúdo confidencial fora do projeto público. Apenas textos prontos para publicação entram em editorial/posts/. Use price.txt como modelo, nas duas línguas. Na primeira linha informe a data editorial ISO, a categoria (guide, analysis ou news) e a ordem de destaque dentro do dia. Use fontes HTTPS, nomes permanentes de página e referências verificáveis. Atualize textos sem trocar os nomes de página. Não programe datas futuras neste diretório.
Execute python3.12 editorial/build.py na raiz. Revise as duas capas, páginas, fontes, traduções, RSS e sitemap. Para retirar uma publicação remova também os dois HTML correspondentes do pacote público. Publique somente os arquivos públicos, incluindo blog/, journal.css, journal.js, robots.txt, sitemap.xml e os PDFs conforme indicado acima. Não inclua editorial/ no pacote. Confira o domínio após o deploy.

## Método editorial para explicações de mercado
Comece por uma decisão concreta, como aceitar uma caixa de manga para uma viagem. Explique a propriedade física que muda essa decisão. Mostre o efeito econômico com unidades e uma conta que o leitor consiga refazer. Apresente cada instrumento quando surgir o problema que ele tenta resolver. Identifique o risco residual e quem o suporta. Formule a objeção mais forte, uma alternativa simples e uma observação que faria a AKIN rever a hipótese. Retome a cena inicial no fechamento. Varie o formato e, em notícias, abra pelo fato verificado.

Use fontes primárias para dados e literatura acadêmica pertinente para os mecanismos. Separe valor da produção, faturamento e liquidez, dados e simulações, propostas e produtos disponíveis. Não deduza ausência de seguro ou de mercado físico da falta de futuros. Alterne culturas, praças e etapas, do financiamento de insumos à venda, à formação de referências e à possível proteção de preço.

## Participação no AKIN Insights

O gerador inclui links de compartilhamento por idioma. Em cada artigo, #discussion abre a área de comentários. Em artigos e índices, #contribute recebe pautas e textos completos.

No Table Editor do Supabase, filtre akin_insights_inbox por status pending. Revise o conteúdo e remova dados pessoais antes de aprovar. Altere para published apenas comentários autorizados para exibição pública. Use declined para recusar e reviewed para registrar análise. As propostas ficam privadas. Combine autorização, crédito e edição com o autor antes de preparar um post bilíngue em editorial/posts. Nunca copie o e-mail de contato para o site ou o Git.

Comece cada pauta com uma decisão concreta do produtor. Mostre a unidade, o risco, a referência observável e o que permanece descoberto. Separe dados reais de simulações e projetos futuros de produtos disponíveis.
