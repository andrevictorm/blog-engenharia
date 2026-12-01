# Teste de publicação no Facebook

Data/hora: 2026-11-30 22:13:40
Post: "Mito x verdade: AEP da NR-17" (Instagram, 09/11)
Página: 111857143636558 (Eng. André Victor)

## Resultado
- (a) IG_ACCESS_TOKEN existe: sim
- (b) GET /me: HTTP 200, id 29037373972587907, nome "André Victor"
- (c) GET /111857143636558?fields=access_token,name: HTTP 200, nome "Eng. André Victor", token da Página obtido: sim
- (d) Upload das 6 fotos (published=false): FALHOU nas 6 (HTTP 403)
  - code 200, type OAuthException
  - message: "(#200) The permission(s) pages_manage_posts are not available. It could because either they are deprecated or need to be approved by App Review."
- (e) Post no feed: não executado (fotos falharam)

## Post publicado?
Não. Nenhum ID de post.

## Permissão que falta
pages_manage_posts (precisa estar no app da Meta, aprovada no App Review ou app em modo Desenvolvimento com o André como administrador/testador, e o token gerado com essa permissão).
