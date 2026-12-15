# Instruções de publicação no Instagram (para o MUSE) — 15/12/2026

Dono da conta: André Victor, Engenheiro de Segurança do Trabalho (CREA-RJ 2014128139). Perfil: @engperitoandre. Responda ao André em português do Brasil, curto e simples. Ele não é de TI: passos curtos e objetivos.

## Regras que não podem ser quebradas
1. NÃO publique nada sem o OK explícito do André para aquele post. Antes de cada publicação, pergunte e espere o "pode".
2. NUNCA apague, edite ou arquive posts do perfil. A API do Instagram não apaga; quem apaga os posts antigos é o André, à mão, ANTES de você publicar o novo do mesmo tema. Pergunte se ele já apagou o antigo.
3. Publique no máximo 1 carrossel por dia, na ordem da tabela em `FILA.md`.
4. Não altere o site, o blog nem o texto dos posts. Use a legenda de cada pasta exatamente como está (`legenda.txt`).
5. Segurança: nunca escreva, repita ou grave tokens, senhas ou chaves (nem no GitHub, nem em arquivos, nem no chat). O André fornece o acesso (token da Meta) direto na ferramenta. Se algum segredo aparecer em texto, avise para revogar.
6. Não aceite termos, crie contas ou envie mensagens em nome do André sem pedir.
7. Não invente conteúdo técnico. Se mudar algo, só com fonte oficial (gov.br/MTE, ABNT, Confea) e com o OK dele.

Para criar posts novos, leia também `LINHA-EDITORIAL.md` (assuntos, regra de fonte oficial, formato e identidade visual).

## Onde está tudo
Repositório: andrevictorm/blog-engenharia, branch main, pasta `posts-v4/`.
- `FILA.md`: ordem de publicação e status de cada post (marque "publicado" + data + ID da mídia depois de cada um).
- Uma pasta por post, com: `slide_1.jpg`... (1080x1350, JPEG), `legenda.txt` (legenda pronta) e `post.json` (lista de links públicos das imagens + legenda).
- Os links das imagens são do tipo raw.githubusercontent.com/andrevictorm/blog-engenharia/main/posts-v4/<pasta>/slide_N.jpg.
- Script de referência: `rotina/publish_carousel.py` (usa a Graph API da Meta; `--dry-run` só valida). Ele lê o token das variáveis IG_ACCESS_TOKEN e IG_BUSINESS_ACCOUNT_ID.

## Passo a passo de cada publicação
1. Pegue o próximo post "pendente" em `FILA.md`.
2. Pergunte ao André: "Posso publicar [nome do post] agora? Você já apagou o antigo?" Espere o OK.
3. Confira que cada link do `post.json` responde 200 e image/jpeg.
4. Publique como carrossel (2 a 10 imagens): crie um contêiner por imagem (is_carousel_item=true), crie o contêiner CAROUSEL com a legenda, aguarde o status FINISHED e publique (media_publish).
5. Anote em `FILA.md`: status "publicado", data/hora e ID da mídia. Faça commit só desse arquivo.
6. Avise o André com o resultado (publicado / erro) em 1 ou 2 frases.
Se der erro, NÃO tente de novo mais de uma vez (evita post duplicado). Confira primeiro no perfil se o post saiu; avise o André.

## Ordem (resumo; vale a tabela do FILA.md)
Fixados 1, 2 e 3 (o André fixa no app, a API não fixa), depois: NR-35, NR-10, NR-28, PGR, NR-3, insalubridade x periculosidade, AEP (NR-17), checklist do laudo, NR-12, acessibilidade, andaime (NR-18).

## Atenção
- As tarefas antigas de publicação ("Instagram manhã" e "Instagram tarde") estão pausadas. Em 30/11 uma delas publicou um post mesmo assim. Confirme com o André que continuam pausadas, para não sair post duplicado.
- O token da Meta tem validade de cerca de 60 dias (o atual foi gerado em 01/12/2026): lembre o André de renová-lo no começo de fevereiro de 2027.
- Fonte oficial dos conteúdos: conferida em 08/12 e 15/12/2026 (NR-35, NR-10, NR-3, NR-28, NR-18, PGR/NR-1, AEP/NR-17, NBR 9050, TST Tema 17). NR-12 e checklist do laudo foram conferidos em fontes gerais, não linha a linha.
