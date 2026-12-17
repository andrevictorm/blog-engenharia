import json,re,urllib.parse,os
R="https://raw.githubusercontent.com/andrevictorm/blog-engenharia/main/"
OCR=json.load(open("/home/claude/ocr.json"))
GOV="https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/seguranca-e-saude-no-trabalho/ctpp-nrs/normas-regulamentadoras-nrs"
def wa(t): return "https://wa.me/5521994192878?text="+urllib.parse.quote(t)
def clean(t):
    t=re.sub(r'\[?\(?AV[\)\]]?','',t); t=re.sub(r'\s*[—\-–]\s*$','',t); t=re.sub(r'\b0\d\b','',t)
    t=re.sub(r'FALE COM O ENGENHEIRO','Fale com o engenheiro.',t)
    t=re.sub(r'\bO0+\b|^[A-Z] (?=NR)|\bNR-\d+ ?- ','',t); t=re.sub(r'\s+',' ',t).strip(); t=t.replace('"',"'")
    return t[:150].rsplit(' ',1)[0] if len(t)>150 else t
def carousel(folder,n,old=False):
    base=R+("posts/"+folder if old else "posts-v4/"+folder)+"/slide_%d.jpg"
    key=folder
    s='<p style="text-align:center;font-size:.9em;opacity:.75;margin-bottom:6px">Deslize para ver os %d slides →</p>\n<div style="display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 14px;-webkit-overflow-scrolling:touch">\n'%n
    for i in range(1,n+1):
        a=clean(OCR.get(folder,[""]*n)[i-1]) if folder in OCR else "Slide %d de %d"%(i,n)
        a="Slide %d de %d: %s"%(i,n,a) if a else "Slide %d de %d"%(i,n)
        s+='<img alt="%s" src="%s" style="flex:0 0 auto;height:min(520px,72vh);width:auto;scroll-snap-align:center;border-radius:10px;box-shadow:0 2px 10px rgba(10,33,71,.18)">\n'%(a,base%i)
    return s+'</div>\n'
def cover(slug,alt): return '<p style="text-align:center"><img alt="%s" src="%scapa-%s.jpg" style="width:100%%;max-width:760px;height:auto;border-radius:10px"></p>\n'%(alt,R+"blog/",slug)
def cta(intro,msg): return '<h2>Precisa de apoio técnico?</h2>\n<p>Sou o Eng. André Victor (CREA-RJ 2014128139), engenheiro de produção e de segurança do trabalho, e atendo o Rio de Janeiro. %s Faça seu orçamento agora pelo <a href="%s" rel="noopener" target="_blank"><b>WhatsApp: (21) 99419-2878</b></a>.</p>\n'%(intro,wa(msg))
def credit(ai=False): return '<p style="font-size:.85em;opacity:.7">%s</p>\n'%("Imagem de capa gerada por inteligência artificial (Magnific)." if ai else "Foto de capa: Freepik.")
def src(t): return '<p style="font-size:.9em;opacity:.85"><b>Fonte:</b> %s Este texto é informativo e não substitui a análise técnica do seu caso.</p>\n'%t
NOTE='<p><i>Confira sempre o texto vigente da norma no <a href="%s" rel="noopener" target="_blank">site do governo (gov.br)</a>, porque as normas mudam e cada atividade tem as suas particularidades.</i></p>\n'%GOV
NRS='<a href="%s" rel="noopener" target="_blank">Normas Regulamentadoras (NR)</a>'%GOV
P={}
# ---------- NR-35
P["nr35"]=dict(slug="nr35",pf=None,body=cover("nr35","NR-35: curso de trabalho em altura 100% online ainda vale? O que mudou em 2026")+'''<p>Se a sua empresa trabalha em altura, uma mudança de 2026 mexe diretamente com os treinamentos da NR-35. A <b>Portaria MTE 1.259/2026</b>, publicada em 16/07/2026, incluiu na norma o item que diz que os treinamentos previstos nela devem ser <b>presenciais</b>. Isso muda a resposta para a pergunta que mais aparece: o curso de altura 100% online ainda vale?</p>
<p>Abaixo, o resumo em slides e, depois, a explicação de cada ponto, do jeito que ajuda quem precisa decidir o que fazer na prática.</p>
'''+carousel("2026-11-03-nr35-treinamento",7)+'''<h2>O que mudou, em resumo</h2>
<p>A NR-35 é a norma que trata do trabalho em altura. A mudança de 2026 mexe em dois pontos principais: a forma de dar o treinamento (agora presencial) e a escada fixa vertical (usada como acesso ou posto de trabalho em altura, passa a exigir análise de risco prévia). Os dois pontos estão explicados a seguir.</p>
<h2>Mito: "o curso de NR-35 pode ser feito por EAD"</h2>
<p>Pela nova regra, não. Os treinamentos previstos na norma devem ser presenciais. Na prática, um curso feito 100% à distância deixou de ser opção para quem vai treinar agora. Antes de contratar, confirme com a empresa de treinamento como o curso será dado e peça o programa por escrito.</p>
<h2>Atenção ao prazo: e quem já fez curso híbrido?</h2>
<p>Quem já treinava em modalidade híbrida (parte online, parte presencial) tem <b>um ano de transição</b> para se adequar, refazendo ou completando a parte presencial. Quem vai fazer o curso agora precisa seguir a regra nova desde já. Por isso vale levantar quais funcionários têm certificado de curso híbrido e quando cada um precisa ser regularizado.</p>
<h2>Escada fixa vertical também entrou na regra</h2>
<p>A mudança também alcançou a escada fixa vertical. Usá-la como acesso ou posto de trabalho em altura deve ser precedido de <b>análise de risco</b>. Ou seja: não basta existir a escada. É preciso avaliar o risco de usá-la e registrar essa avaliação. Um bom primeiro passo é listar todas as escadas fixas verticais da empresa.</p>
<h2>Erro comum: guardar o certificado e esquecer o resto</h2>
<p>Ter o certificado do treinamento em dia é importante, mas ele <b>não substitui a análise de risco</b> do trabalho em altura. São coisas diferentes: o certificado mostra que a pessoa foi treinada, e a análise de risco mostra que a atividade foi avaliada antes de começar. Em uma fiscalização ou em uma perícia, os dois documentos podem ser pedidos.</p>
<h2>Checklist rápido: sua empresa está em dia?</h2>
<ol>
<li><b>Os treinamentos são presenciais?</b> Confira o formato dos cursos contratados e dos que estão para vencer.</li>
<li><b>Os cursos híbridos estão mapeados?</b> Liste quem fez curso nessa modalidade e planeje a adequação dentro do ano de transição.</li>
<li><b>As escadas fixas verticais estão listadas?</b> Faça o levantamento de onde elas existem e como são usadas.</li>
<li><b>A análise de risco está registrada?</b> Verifique se existe registro para as atividades em altura da empresa.</li>
</ol>
<p>Se algum item ficou sem resposta, vale resolver antes de um acidente, de uma fiscalização ou de uma ação trabalhista.</p>
'''+NOTE+cta("Posso ajudar a conferir a situação da sua empresa, com laudos, vistorias e adequação às NRs.","Olá, André. Li o artigo sobre a NR-35 e gostaria de conversar.")+src("Ministério do Trabalho e Emprego (MTE), NR-35 e Portaria MTE 1.259/2026.")+credit())
# ---------- PGR teste
P["pgr-teste"]=dict(slug="pgr-teste",body=cover("pgr-teste","O PGR da sua empresa passa na fiscalização? Faça o teste rápido")+'''<p>Se a fiscalização chegasse hoje, o PGR da sua empresa passaria? Desde 26 de maio de 2026, a NR-1 inclui de forma expressa os riscos psicossociais (como estresse, assédio e violência no trabalho) no gerenciamento de riscos ocupacionais e no PGR. Este teste tem 4 perguntas e leva 1 minuto. Os slides trazem as perguntas; abaixo explico por que cada uma importa.</p>
'''+carousel("2026-11-02-pgr-teste",6)+'''<h2>1. O PGR inclui os riscos psicossociais?</h2>
<p>Estresse, assédio, burnout e violência no trabalho fazem parte do inventário de riscos. A atualização da NR-1 sobre o tema passou a valer em maio de 2026, então um PGR que só fala de riscos físicos e químicos pode estar incompleto.</p>
<h2>2. Existe um plano de ação?</h2>
<p>Identificar o risco não basta. As medidas precisam estar definidas e registradas, não só na boa intenção de quem coordena.</p>
<h2>3. Cada ação tem um responsável?</h2>
<p>Plano sem responsável e sem prazo tende a não sair do papel. Defina quem faz o quê, e até quando.</p>
<h2>4. Alguém acompanha se as medidas funcionam?</h2>
<p>Sem acompanhamento, o plano fica só no papel. A revisão periódica mostra se o risco realmente diminuiu.</p>
<h2>O que fazer se respondeu "não" ou "não sei"</h2>
<ol><li>Reveja o inventário de riscos e inclua os fatores psicossociais.</li><li>Transforme cada risco em ação, com responsável e prazo.</li><li>Registre o que foi feito e como será acompanhado.</li><li>Marque uma data para revisar o PGR com calma, antes que vire problema.</li></ol>
'''+NOTE+cta("Posso avaliar o PGR da sua empresa e indicar os próximos passos.","Olá, André. Li o artigo sobre o teste do PGR e gostaria de conversar.")+src('MTE, <a href="https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/manuais-e-publicacoes/2026/perguntas-e-respostas-gro-pgr-maio-2026" rel="noopener" target="_blank">Perguntas e respostas sobre GRO/PGR (maio de 2026)</a>.')+credit())
# ---------- checklist laudo
P["checklist-laudo"]=dict(slug="checklist-laudo",body=cover("checklist-laudo","Vai contratar um laudo? Faça 5 perguntas antes de fechar o serviço")+'''<p>Um laudo mal feito custa caro: pode ser contestado, recusado ou não servir para o que você precisa. Antes de contratar, faça estas 5 perguntas. Os slides resumem, e abaixo explico cada uma.</p>
'''+carousel("2026-11-03-checklist-laudo",7)+'''<h2>1. Quem assina é profissional habilitado?</h2>
<p>Confirme o registro no CREA e a atribuição para aquele tipo de serviço. Peça o número do registro e consulte.</p>
<h2>2. Haverá ART?</h2>
<p>A ART (Anotação de Responsabilidade Técnica) registra quem responde tecnicamente pelo serviço. Ela é exigida pela Lei 6.496/1977 nos contratos de serviços de engenharia e deve ser registrada no CREA antes do início do serviço. Peça o número e confira.</p>
<h2>3. Terá vistoria no local?</h2>
<p>Laudo sério parte da observação do ambiente real, com registro de fotos e das condições encontradas.</p>
<h2>4. O escopo está claro?</h2>
<p>Defina o que será avaliado, qual a finalidade do laudo e o que fica de fora. Escopo vago gera conflito depois.</p>
<h2>5. Método e base técnica estão citados?</h2>
<p>Normas, critérios e conclusões devem estar explicados de forma que outro profissional consiga entender.</p>
<h2>Resumo para guardar</h2>
<ol><li>Registro no CREA e atribuição conferidos.</li><li>ART prevista na proposta, com registro antes do início do serviço.</li><li>Vistoria no local, com fotos.</li><li>Escopo e finalidade por escrito.</li><li>Método e normas citados no laudo.</li></ol>
'''+NOTE+cta("Precisa de laudo ou vistoria no RJ? Conte sua situação e eu explico o caminho. Cada caso é analisado individualmente.","Olá, André. Li o artigo sobre contratar um laudo e gostaria de conversar.")+src("CREA-RJ e Confea (registro profissional e ART); Lei 6.496/1977.")+credit())
# ---------- NR-3
P["nr3"]=dict(slug="nr3",ai=False,body=cover("nr3","NR-3: embargo e interdição são a mesma coisa? O que a fiscalização olha primeiro")+'''<p>Sua obra ou empresa pode ser interditada amanhã? Responda ao quiz nos slides e descubra o que a fiscalização olha primeiro. Abaixo, as respostas explicadas.</p>
'''+carousel("2026-11-04-quiz-nr3",7)+'''<h2>Embargo e interdição são a mesma coisa?</h2>
<p>Não. Pela NR-3, o embargo vale para a obra. A interdição vale para o estabelecimento, o setor de serviço, a máquina ou o equipamento.</p>
<h2>O que é grave e iminente risco?</h2>
<p>Segundo a NR-3, é toda condição de trabalho que possa causar acidente ou doença relacionada ao trabalho com lesão grave à integridade física do trabalhador.</p>
<h2>Mito: "só interdita depois do acidente"</h2>
<p>Verdade: a definição fala em risco que <i>possa</i> causar lesão grave. A fiscalização avalia a condição, não só o que já aconteceu.</p>
<h2>Erro comum: PGR na gaveta não protege ninguém</h2>
<p>Documento sem prática em campo não reduz risco. O que vale é a medida de controle funcionando no dia a dia.</p>
<h2>Confira hoje, antes que alguém cobre</h2>
<ol><li>Riscos identificados e atualizados.</li><li>Proteções e controles no local.</li><li>Treinamentos em dia.</li><li>Máquinas e equipamentos em condição segura.</li></ol>
'''+NOTE+cta("Se quiser uma vistoria técnica independente, faço laudo e vistoria como engenheiro de segurança do trabalho.","Olá, André. Li o artigo sobre embargo e interdição (NR-3) e gostaria de conversar.")+src(NRS+" (NR-3).")+credit(True))
# ---------- NR-10
P["nr10"]=dict(slug="nr10",body=cover("nr10-prontuario","Nova NR-10: sua empresa já revisou o prontuário elétrico? Teste rápido de 4 perguntas")+'''<p>O MTE aprovou a nova redação da norma de segurança em instalações elétricas e serviços em eletricidade (Portaria MTE 737/2026, publicada em 01/06/2026). A nova NR-10 passa a valer em <b>1º de junho de 2027</b>, então ainda dá tempo de se preparar. Faça o teste de 4 perguntas nos slides e veja se a sua empresa está em dia.</p>
'''+carousel("2026-11-04-quiz-nr10",7)+'''<h2>1. A norma mudou. E o seu prontuário?</h2>
<p>Prontuário das instalações elétricas, procedimentos e diagramas que ficaram parados no tempo podem não refletir a norma atual.</p>
<h2>2. Quem mexe na rede está habilitado?</h2>
<p>Treinamento, autorização e registro de quem trabalha com eletricidade precisam estar em dia e comprovados no papel.</p>
<h2>3. Existe análise de risco antes do serviço?</h2>
<p>Eletricidade não perdoa improviso. Procedimento, bloqueio e etiquetagem fazem a diferença entre rotina e acidente.</p>
<h2>4. Quando foi a última vistoria elétrica?</h2>
<p>Quadros, aterramento e proteções se desgastam. Inspeção periódica por profissional habilitado ajuda a achar o problema antes.</p>
<h2>Errou uma ou mais? Vale revisar com calma</h2>
<ol><li>Confira o texto vigente da norma e o prazo de adequação (Portaria MTE 737/2026).</li><li>Revise o prontuário, os procedimentos e os diagramas.</li><li>Verifique treinamentos e autorizações.</li><li>Agende uma vistoria elétrica por profissional habilitado.</li></ol>
'''+NOTE+cta("Faço vistoria, laudo e adequação em instalações elétricas como engenheiro de segurança do trabalho.","Olá, André. Li o artigo sobre a nova NR-10 e gostaria de conversar.")+src("MTE, Portaria MTE 737/2026 (publicada em 01/06/2026) e "+NRS+" (NR-10).")+credit())
# ---------- NR-12
P["nr12"]=dict(slug="nr12",body=cover("nr12-mitos","NR-12: 4 mitos sobre proteção de máquinas que colocam a mão do operador em risco")+'''<p>Máquina antiga não precisa de proteção? Esse mito coloca a mão do operador em risco. Veja os 4 mitos mais comuns sobre segurança em máquinas (NR-12) nos slides e, abaixo, explicados um a um.</p>
'''+carousel("2026-11-05-nr12-mitos",7)+'''<h2>Mito 1: "Tirei a proteção porque atrapalhava a produção"</h2>
<p>Proteção removida ou burlada é um dos erros mais graves em máquinas. Se atrapalha, o problema é o projeto, e não se resolve tirando a proteção.</p>
<h2>Mito 2: "Parada de emergência é só enfeite"</h2>
<p>Nas máquinas em que a norma exige, o botão precisa estar acessível, funcionar de fato e ser testado. Um dispositivo que ninguém verifica não protege ninguém. Atenção: alguns anexos da NR-12 dispensam o botão em máquinas específicas, então confira o caso da sua máquina.</p>
<h2>Mito 3: "Pra limpar ou regular, é só desligar rapidinho"</h2>
<p>Manutenção e limpeza pedem procedimento, com bloqueio de energia e etiquetagem. Máquina que religa sozinha ou por engano machuca.</p>
<h2>Mito 4: "Treinamento é só uma assinatura na lista"</h2>
<p>O operador precisa conhecer os riscos da máquina e saber o que fazer. Capacitação real e manual atualizado fazem parte da prevenção.</p>
<h2>Como está a sua máquina hoje?</h2>
<ol><li>As proteções estão no lugar?</li><li>A parada de emergência foi testada?</li><li>Existe procedimento de bloqueio de energia?</li><li>O operador está treinado?</li></ol>
<p>Se alguma resposta for "não sei", vale uma avaliação técnica.</p>
'''+NOTE+cta("Faço avaliação técnica de máquinas e posso analisar o seu caso.","Olá, André. Li o artigo sobre proteção de máquinas (NR-12) e gostaria de conversar.")+src(NRS+" (NR-12).")+credit())
# ---------- acessibilidade
P["acess"]=dict(slug="acess",ai=False,body=cover("acessibilidade","Acessibilidade: 4 erros comuns em vistorias, com a NBR 9050")+'''<p>Muita gente acha que um prédio é acessível só porque tem rampa. Estes são os 4 erros mais comuns que aparecem em vistorias de acessibilidade. Os slides resumem, e abaixo explico cada um.</p>
'''+carousel("2026-11-06-acessibilidade-erros",6)+'''<h2>Erro 1: usar norma desatualizada</h2>
<p>A referência principal é a ABNT NBR 9050 (edição 2020). Projeto ou reforma baseado em versão antiga pode ficar fora do padrão. Confira sempre a edição vigente.</p>
<h2>Erro 2: achar que a 9050 cobre o piso tátil</h2>
<p>A sinalização tátil e visual no piso tem norma própria: a ABNT NBR 16537. Piso tátil instalado sem ela costuma gerar rota confusa.</p>
<h2>Erro 3: rampa só "para constar"</h2>
<p>A rampa existe, mas inclinação, corrimão, largura e piso antiderrapante não seguem a norma. Rampa fora do padrão pode ser mais um risco do que uma solução.</p>
<h2>Erro 4: esquecer a rota completa</h2>
<p>Não basta a entrada: banheiro, elevador, sinalização e vagas precisam formar um caminho contínuo. Uma vistoria técnica avalia o conjunto.</p>
<h2>Use como checklist</h2>
<ol><li>A norma consultada é a edição vigente da NBR 9050?</li><li>A sinalização tátil segue a NBR 16537?</li><li>A rampa atende inclinação, corrimão, largura e piso?</li><li>Existe caminho contínuo da entrada até banheiro, elevador e vagas?</li></ol>
<p>Quer testar seus conhecimentos sobre rampas? Veja também o <a href="/2026/11/quiz-de-acessibilidade-sua-rampa.html">quiz de acessibilidade</a>.</p>
<p><i>Confira sempre a edição vigente das normas da ABNT, porque elas são atualizadas e cada edificação tem suas particularidades.</i></p>
'''+cta("Se tem dúvida sobre o seu imóvel, posso fazer uma vistoria com laudo.","Olá, André. Li o artigo sobre erros de acessibilidade e gostaria de conversar.")+src("ABNT, NBR 9050:2020 e NBR 16537 (consulte sempre o texto oficial e a edição vigente).")+credit(True))
# ---------- andaime
P["andaime"]=dict(slug="andaime",body=cover("andaime-nr18","Queda de andaime: o que falhou? Erros comuns e checklist da NR-18")+'''<p>Casos de queda em obra se repetem, e quase sempre há falhas de projeto, proteção ou inspeção por trás. Veja os 3 erros mais comuns em andaimes, sem citar nenhum caso específico. Os slides resumem, e abaixo explico cada ponto.</p>
'''+carousel("2026-11-05-andaime-nr18",7)+'''<h2>Erro 1: andaime montado sem projeto e sem responsável</h2>
<p>A NR-18 prevê projeto de montagem feito por profissional legalmente habilitado. A norma traz exceções, como a torre única baixa, que segue o manual do fabricante. Montar "no olho" é risco.</p>
<h2>Erro 2: sem guarda-corpo e sem piso completo</h2>
<p>Desde a Portaria MTE 836/2026 (publicada no DOU em 15/05/2026), a NR-18 exige guarda-corpo e rodapé em todo o perímetro do andaime, exceto do lado da face de trabalho. Plataforma com vão, tábua solta ou sem proteção lateral transforma um deslize em queda. Confira o piso antes de subir.</p>
<h2>Erro 3: ninguém inspeciona antes do turno</h2>
<p>Andaime muda com chuva, vento, carga e desmontes parciais. Inspeção periódica e registro ajudam a achar o problema antes do acidente.</p>
<h2>Mito: "foi só um piso baixo, não precisa de cuidado"</h2>
<p>Mito. Queda de qualquer altura pode ferir. A NR-35 vale a partir de 2 m, mas abaixo disso o risco continua.</p>
<h2>Antes de subir, pergunte</h2>
<ol><li>Há projeto e responsável?</li><li>O piso está completo e travado?</li><li>Há guarda-corpo e rodapé?</li><li>A inspeção foi feita hoje?</li><li>O pessoal está treinado?</li></ol>
'''+NOTE+cta("Faço vistoria técnica da sua obra, com laudo e inspeção.","Olá, André. Li o artigo sobre queda de andaime e gostaria de conversar.")+src(NRS+" (NR-18) e Portaria MTE 836/2026 (DOU de 15/05/2026).")+credit())
# ---------- keep-text posts (texto original preservado): marcadores @@INTRO@@ e @@REST@@
def keep(slug,alt,folder,n,old=False,ai=False):
    return dict(slug=slug,keep=True,body=cover(slug,alt)+"@@INTRO@@"+(carousel(folder,n,old) if folder else "")+"@@REST@@"+credit(ai))
P["quem-assina-pgr"]=keep("quem-assina-pgr","Quem pode assinar o PGR? O que o Ministério do Trabalho diz",None,0)
P["laudo-insalubridade"]=keep("laudo-insalubridade","Laudo de insalubridade é obrigatório? O que diz a CLT",None,0)
P["aep-nr17"]=keep("aep-nr17","AEP da NR-17 e a ergonomia na empresa: mito ou verdade","2026-11-09-aep-nr17",6)
P["insalubridade-periculosidade"]=keep("insalubridade-periculosidade","Insalubridade e periculosidade: dá para receber os dois adicionais?","2026-11-06-insalubridade-periculosidade",6)
P["quiz-rampa"]=keep("quiz-rampa","Quiz de acessibilidade: sua rampa passaria numa vistoria?","2026-11-03-1951",7,old=True,ai=False)
os.makedirs("/home/claude/blog-engenharia/blog/posts-html",exist_ok=True)
for k,v in P.items():
    open("/home/claude/blog-engenharia/blog/posts-html/%s.html"%k,"w",encoding="utf-8").write(v["body"])
    print(k,len(v["body"]))
