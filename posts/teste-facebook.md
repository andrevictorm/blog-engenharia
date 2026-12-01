# Teste Facebook (carrossel AEP NR-17)

Data/hora: 2026-12-01 23:08 UTC

- (a) IG_ACCESS_TOKEN existe: sim
- (b) /me: HTTP 200 — André Victor (id 29037373972587907)
- (c) Página 111857143636558: HTTP 200 — Eng. André Victor; token da Página obtido: sim
- (d) Fotos não publicadas (published=false):
  - slide_1: HTTP 200 — id 1578802814273411
  - slide_2: HTTP 200 — id 1578802847606741
  - slide_3: HTTP 200 — id 1578802894273403
  - slide_4: HTTP 200 — id 1578802934273399
  - slide_5: HTTP 200 — id 1578802980940061
  - slide_6: HTTP 200 — id 1578803020940057
- (e) Post no feed: HTTP 200 — **publicado**, ID 111857143636558_1578803060940053

## Observações
- Uma 1ª tentativa da etapa (d) usando o token de usuário falhou nas 6 fotos: HTTP 403, code 200, OAuthException, "(#200) Unpublished posts must be posted to a page as the page itself." Nada foi criado. (Nessa tentativa b/c também falharam por bug do meu script.)
- Após corrigir o script e usar o token da Página, tudo funcionou. O post foi publicado uma única vez.
