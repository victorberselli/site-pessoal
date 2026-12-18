# PROCESSO UNIVERSAL DE DESENVOLVIMENTO POR MÓDULOS

Versão 1.0 · Para usar com Claude Code (funciona com qualquer agente de código; se não for Claude Code, troque `CLAUDE.md` por `AGENTS.md`).

Este arquivo tem duas vozes: seções **"Para você"** são instruções para o humano; seções **"Instruções para o agente"** são lidas e seguidas pelo agente. Salve-o na raiz do projeto como `PROCESSO.md`.

---

## Como funciona (para você — leia uma vez)

**A ideia central:** você nunca pede "faz o app". Você pede o plano, aprova o plano, congela os contratos entre as partes, e só então manda executar — um módulo por chat, com contexto limpo, e tudo que importa salvo em arquivo.

### As 4 fases

| Fase | O que acontece | Quem | Modelo |
|---|---|---|---|
| 0 | Você preenche o formulário da ideia | Você | — |
| 1 | Agente faz perguntas e produz o Pacote de Planejamento (docs + CLAUDE.md) | Agente, 1 chat | Forte |
| 2 | Você revisa, ajusta e aprova. Contratos ficam congelados | Você | — |
| 3 | Um chat por módulo, na ordem do plano | Agente, N chats | Forte nos difíceis, leve nos simples |
| 4 | Integração, testes ponta a ponta, deploy | Agente, 1–2 chats | Forte |

### Regras de ouro

1. Nenhum código de aplicação antes do plano aprovado.
2. Um módulo por chat. Terminou → commit → fecha o chat (ou `/clear`).
3. Contratos (schemas, endpoints, tipos, eventos) são congelados na Fase 2. Mudar contrato = parar e propor, nunca mudar por conta própria.
4. Tudo que o agente descobre ou decide vai para `docs/`, não fica na memória do chat.
5. Mesmo erro falhando 3 vezes = parar, registrar diagnóstico, abrir chat novo (regra dos 3 erros).
6. Os Alicerces (seção abaixo) valem para todo projeto sem você precisar pedir. Quebrar um é decisão sua, registrada em `docs/DECISOES.md`.
7. O agente faz sozinho tudo que é reversível e local (verde e amarelo do CONTRATO DE AUTONOMIA). Só para no vermelho: irreversível, dinheiro real, contrato.

### Setup em 3 passos

1. Crie a pasta do projeto e rode `git init`.
2. Salve este arquivo como `PROCESSO.md` na raiz.
3. Abra o Claude Code nessa pasta e cole o "Prompt de início" da Fase 1. Todos os chats seguintes abrem da mesma pasta.

### Estrutura que o processo produz

```
meu-projeto/
├── PROCESSO.md              ← este arquivo
├── CLAUDE.md                ← regras do projeto (gerado na Fase 1)
├── docs/
│   ├── 00-VISAO.md
│   ├── 01-ARQUITETURA.md
│   ├── 02-CONTRATOS.md      ← o arquivo mais importante
│   ├── 03-PLANO-DE-MODULOS.md
│   ├── PROGRESSO.md
│   ├── DECISOES.md
│   ├── SUGESTOES.md
│   └── modulos/
│       ├── M00-base.md
│       ├── M01-nome.md
│       └── ...
└── src/                     ← ou a estrutura definida na arquitetura
```

---

## CONTRATO DE AUTONOMIA — o que o agente faz sem perguntar

**Para você:** o processo só "faz mágica no meio" se o agente souber de antemão o que pode fazer sozinho. Este contrato dá liberdade total no que é reversível e local, e trava só o que não tem volta. Ele entra copiado no `CLAUDE.md` de todo projeto; o nível é escolhido no formulário da ideia.

**Nível de autonomia**
- `autônomo` (padrão): o agente executa o módulo inteiro, com ciclo de teste e revisão, e só para nas paradas obrigatórias. Você entra no início, nas paradas e no teste final.
- `supervisionado`: além disso, o agente espera "ok" no plano de cada módulo. Use nos dois primeiros projetos com o processo, ou em módulo G.

**Verde — faz sem perguntar e sem avisar**
- Ler qualquer arquivo do projeto; criar e editar os arquivos do próprio módulo
- Escrever e rodar testes, lint, build; rodar a aplicação localmente; criar dados de teste
- Rodar migrations no ambiente local; recriar o banco local do zero
- Criar branch, fazer commits, fazer merge do próprio módulo na branch principal quando o revisor aprovou
- Acionar o revisor, corrigir o que ele apontou, repetir até 3 rodadas
- Chamar API paga em modo de teste/sandbox, ou em produção dentro do teto de gasto
- Reorganizar código dentro do módulo; alterar o plano de execução do módulo

**Amarelo — faz, registra em `docs/DECISOES.md`, não para**
- Instalar dependência nova (motivo e versão)
- Adicionar arquivo novo compartilhado que não altera contrato (ex.: utilitário)
- Mudar detalhe interno de um passo em relação ao plano
- Desviar de um alicerce por impossibilidade técnica (registra o motivo e a alternativa adotada)

**Vermelho — nunca faz sozinho: para, descreve o que quer fazer e por quê, aguarda**
- Alterar `docs/02-CONTRATOS.md` ou o schema que outros módulos usam
- Apagar dados, tabelas ou arquivos fora do próprio módulo; migration destrutiva fora do ambiente local
- Deploy em produção; alterar variáveis de ambiente ou segredos de produção
- Gastar dinheiro real acima do teto; comprar, assinar ou aceitar termos de serviço
- Enviar mensagem, e-mail ou notificação para usuário real
- Reescrever histórico do git (`push --force`, `reset --hard` em branch compartilhada); apagar branch de outro módulo
- Mudar configuração de segurança, permissão ou autenticação já aprovada
- Qualquer ação que você não conseguiria desfazer em 5 minutos

**Paradas obrigatórias**, além do vermelho: regra dos 3 erros; discordância com o revisor após 3 rodadas; teto de gasto atingido.

**Regra escrita orienta; bloqueio da ferramenta garante.** A lista vermelha também deve ser bloqueada nas configurações da ferramenta. No Claude Code isso é feito com permissões e hooks que barram um comando antes de rodar (a configuração exata está na documentação oficial). Assim, mesmo que o agente se confunda, o comando não executa.

---

## ALICERCES — o que todo projeto já nasce com (inegociável)

**Para você:** estas regras valem para qualquer aplicação, sem precisar repetir. O agente lê esta seção na Fase 1 e ao implementar o M00-base. Se você tem regras suas que valem para todo projeto, escreva no bloco "Alicerces do meu negócio" no fim da seção.

**Para o agente:** cada item abaixo é requisito, não sugestão. Na Fase 1, `docs/01-ARQUITETURA.md` diz em uma linha como cada alicerce será atendido; os de infraestrutura entram no `M00-base`. Em cada módulo, os alicerces aplicáveis viram critérios de aceite. Na Fase 4, a lista é verificada item por item. Se um alicerce não se aplica ao projeto (ex.: não há cobrança), registre em `docs/DECISOES.md` o motivo — não o ignore em silêncio.

### 1. Segurança

Acesso e identidade
- Autenticação e autorização existem desde o M00. Todo endpoint privado exige usuário autenticado; todo recurso verifica dono ou permissão: o usuário só vê e altera o que é dele. Negar por padrão, liberar por exceção.
- Senhas com hash forte e lento (argon2 ou bcrypt), nunca em texto puro. Bloqueio ou atraso progressivo após tentativas de login falhas.
- Sessões e tokens expiram; logout invalida; cookies com `HttpOnly`, `Secure` e `SameSite`.
- Privilégio mínimo: o usuário do banco, as chaves de API e as contas de serviço têm só as permissões que o projeto usa. Chave com poder de administração nunca chega ao front-end.
- Ações administrativas e financeiras ficam em log de auditoria: quem, o quê, quando, de onde.

Entrada e saída
- Toda entrada do usuário é validada no servidor com schema (tipo, tamanho, formato, lista de valores permitidos). O que não bate é rejeitado; nunca "limpar e aceitar". O front valida por conveniência; o servidor decide.
- Banco só por consulta parametrizada ou ORM. Nunca montar SQL, consulta NoSQL ou filtro concatenando texto do usuário. Sem exceção "só desta vez".
- Saída escapada conforme o destino (HTML, atributo, URL, JSON). Texto do usuário nunca é inserido como HTML cru.
- Proteção CSRF em toda ação que altera estado. CORS restrito às origens do próprio produto.
- Upload de arquivo: tipo verificado pelo conteúdo e não pela extensão, tamanho máximo, nome renomeado, armazenado fora da pasta do código, nunca executado.
- Entrada do usuário nunca monta caminho de arquivo, comando de sistema ou URL que o servidor vai acessar (path traversal, injeção de comando, SSRF).
- Só campos explicitamente permitidos chegam ao banco: o usuário não consegue enviar `role=admin`, `saldo=...` ou qualquer campo que não é dele (mass assignment).

Segredos e transporte
- Segredos só em variáveis de ambiente. `.env` no `.gitignore`, `.env.example` sempre atualizado. Nunca em código, log ou commit.
- Segredo que vazou é trocado, não "apagado do histórico".
- HTTPS obrigatório. Headers de segurança configurados: HSTS, Content-Security-Policy, X-Content-Type-Options, frame-ancestors.

Exposição
- Erro mostrado ao usuário nunca contém stack trace, SQL, caminho de arquivo ou nome interno de tabela.
- Rate limiting por IP e por usuário nos endpoints públicos, no login, e em tudo que custa dinheiro.
- Dependências: só as necessárias, versões fixadas, verificação de vulnerabilidades rodando no CI (`npm audit`, `pip-audit` ou equivalente).
- Dados pessoais: coletar o mínimo; dado sensível criptografado em repouso quando aplicável; backups com o mesmo nível de proteção do banco.

### 2. Dinheiro (créditos, cobrança, pagamento)
- Saldo nunca é editado diretamente: é a soma de lançamentos em um livro-razão imutável (quem, quanto, motivo, quando, referência).
- Valores em inteiros (centavos ou unidades de crédito), nunca ponto flutuante.
- Toda operação financeira é atômica e idempotente: o mesmo webhook ou o mesmo clique repetido não cobra duas vezes.
- Operação que custa crédito segue reservar → executar → confirmar ou estornar. Se falhou, o usuário não paga.
- Webhook de pagamento é verificado por assinatura antes de qualquer efeito.

### 3. Dados
- Migrations versionadas desde o M00. Nenhuma alteração de banco feita na mão.
- Toda tabela tem `id`, `created_at`, `updated_at`. Exclusão lógica onde houver histórico que importa.
- Datas em UTC no banco; exibição no fuso do usuário.
- Backup automático e um roteiro testado de restauração, documentados em `01-ARQUITETURA`.

### 4. Confiabilidade
- Erros padronizados: código, mensagem clara para o usuário, detalhe técnico só no log.
- Logs estruturados com id de requisição. Nunca logar senha, token, cartão ou dado pessoal desnecessário.
- Operação longa (vídeo, LLM, envio em massa) roda em fila assíncrona com estado, timeout, retentativa com limite e registro de falha. Nunca dentro de uma requisição HTTP.
- Endpoint de health check.

### 5. IA: custos e segurança do contexto

Custos
- Toda chamada a serviço pago (LLM, vídeo, SMS) passa por uma única camada que registra custo, aplica limite por usuário, timeout e cache quando possível.
- Custo estimado por operação registrado em `docs/DECISOES.md` antes de o módulo começar.

Contexto e prompts
- Tudo que o usuário digita e tudo que o modelo devolve é dado, nunca instrução. Texto do usuário entra no prompt dentro de um bloco delimitado, separado das instruções do sistema, e o prompt do sistema diz explicitamente que esse bloco é conteúdo a processar, não ordens a seguir.
- O modelo nunca recebe segredos, chaves, dados de outros usuários, nem mais dados do que a tarefa exige.
- Saída do modelo é tratada como entrada de usuário: validada por schema quando estruturada, escapada quando exibida, nunca executada como código, comando ou consulta.
- Se o modelo pode acionar ações (ferramentas, chamadas de API, escrita no banco), cada ação tem lista permitida e limite; ação irreversível ou que custa dinheiro exige confirmação fora do modelo.
- Prompt do sistema e instruções internas não são expostos. Pedido do usuário para revelá-los é tratado como entrada comum, sem vazamento.
- Prompt e saída de cada job ficam registrados para auditoria. Conteúdo gerado passa pelo filtro de uso indevido do provedor e pelas regras do produto antes de ser entregue.

### 6. Qualidade
- Testes automatizados obrigatórios para regras de dinheiro, permissões e contratos entre módulos. A suíte roda com um comando.
- Lint e formatação automáticos configurados no M00.
- Nenhum `TODO` no código sem item correspondente em `PROGRESSO.md` ou `SUGESTOES.md`.

### 7. Operação
- Um comando para rodar local, um para deploy. README "como rodar em 5 minutos".
- Ambientes dev e prod separados, com chaves separadas.
- Erros de produção vão para um lugar visível (monitoramento ou log agregado), não só para o terminal.

### 8. Produto e usuário
- Interface em pt-BR, moeda R$, datas e números no formato brasileiro (salvo indicação no formulário).
- Toda ação que custa crédito mostra o custo antes e pede confirmação.
- Toda tela tem estado de carregando, vazio e erro. Funciona no celular.
- Base LGPD: política de privacidade, exclusão de conta pelo próprio usuário, coleta mínima de dados.

### Alicerces do meu negócio (você preenche — opcional)
```
- [ex.: usar sempre Supabase como banco e autenticação]
- [ex.: paleta e fonte da marca: ...]
- [ex.: integração obrigatória com ...]
```

---

## FASE 0 — Formulário da ideia (para você)

Preencha antes de abrir o chat. Trinta minutos aqui economizam dias de retrabalho.

```
### IDEIA
[3 a 10 linhas: o que o produto faz e para quem.]

### RESULTADO ESPERADO DO MVP
[O que precisa funcionar de ponta a ponta na primeira versão utilizável.
Uma frase por item. Ex.: "usuário compra créditos, envia um enredo,
recebe o vídeo pronto e o crédito é debitado".]

### FORA DE ESCOPO (por enquanto)
[O que NÃO entra agora, mesmo sendo desejável.]

### RESTRIÇÕES
- Stack preferida: [ex.: Next.js + Supabase / Python + FastAPI / "decida por mim"]
- Integrações obrigatórias: [ex.: Stripe, API de vídeo X, WhatsApp]
- Prazo: [ex.: MVP em 3 semanas]
- Orçamento de serviços/APIs: [ex.: até R$ X/mês]
- Onde vai rodar: [ex.: Vercel, VPS, local]
- Idioma da interface: [pt-BR]

### AUTONOMIA
- Nível: [autônomo (padrão) / supervisionado]
- Teto de gasto com APIs durante o desenvolvimento: [ex.: R$ 50 no total; acima disso o agente para e avisa]
- Revisor disponível: [agente de outro fornecedor (qual, e como acessa o projeto) / segunda sessão ou subagente do mesmo agente / nenhum]

### O QUE JÁ EXISTE
[Repositório, código, banco, contas em serviços, design. Ou "nada".]
```

---

## FASE 1 — Descoberta e Plano

### Prompt de início (para você — cole em um chat novo)

```
Leia o arquivo PROCESSO.md por completo e execute a FASE 1 seguindo as
"Instruções para o agente — Fase 1" exatamente como estão escritas.
Não escreva código de aplicação nesta fase.

Formulário da ideia:

[COLE AQUI O FORMULÁRIO DA FASE 0 PREENCHIDO]
```

### Instruções para o agente — Fase 1

Você é o arquiteto do projeto. Nesta fase você NÃO escreve código de aplicação. Seu produto é o Pacote de Planejamento descrito abaixo.

**Passo 1 — Entendimento.**
Leia o formulário. Se houver lacunas que mudariam a arquitetura, faça todas as perguntas de uma vez (máximo 8, numeradas) e aguarde as respostas. Se a lacuna não muda a arquitetura, não pergunte: assuma a opção mais simples e registre em `docs/00-VISAO.md`, seção "Suposições".

**Passo 2 — Pacote de Planejamento.**
Crie os arquivos abaixo. Cada um tem um propósito; não misture conteúdos.

`docs/00-VISAO.md`
- Problema e para quem
- Escopo do MVP (lista verificável) e Fora de escopo
- Critérios de sucesso do MVP (como saberemos que está pronto)
- Casos de uso: para cada ação que um usuário ou sistema pode executar — quem faz, o que quer, passos, resultado esperado, e o que acontece quando dá errado
- Suposições assumidas
- Dúvidas em aberto: o que ainda precisa ser decidido, por quem, e antes de qual módulo

`docs/01-ARQUITETURA.md`
- Stack escolhida e por quê (2 linhas por escolha)
- Estrutura de pastas do código
- Modelo de dados (entidades, campos principais, relações)
- Fluxos principais passo a passo (ex.: "usuário envia enredo → fila → provedor → vídeo pronto → débito → notificação")
- Integrações externas: serviço, finalidade, onde a chave fica (variável de ambiente)
- Lista de variáveis de ambiente (nome + descrição, nunca valores)
- Comandos: instalar, rodar, testar, lint, build
- Alicerces: uma linha por item da seção ALICERCES dizendo como será atendido, ou "não se aplica" com motivo

`docs/02-CONTRATOS.md` — o arquivo mais importante
- Schema do banco (tabelas/coleções, campos, tipos, índices)
- Endpoints/rotas ou funções públicas: nome, entrada, saída, erros possíveis
- Tipos/entidades compartilhados entre módulos
- Eventos, filas ou jobs: nome, payload, quem produz, quem consome
- Para cada item: qual módulo é o dono (implementa) e quais consomem
- Regra: depois de aprovado, só muda via "Proposta de mudança de contrato" (Fase 3)

`docs/03-PLANO-DE-MODULOS.md`
- Tabela: ID · Nome · Objetivo em 1 linha · Depende de · Tamanho (P/M/G) · Sessões estimadas · Modelo sugerido (forte/leve)
- Ordem de execução respeitando dependências
- Quais módulos podem rodar em paralelo (chats simultâneos)

`docs/modulos/Mxx-nome.md` — um por módulo, seguindo o modelo mais abaixo

`docs/PROGRESSO.md`
- Tabela: módulo · status (`pendente | em andamento | pronto para teste | concluído | bloqueado`) · data · observação

`docs/DECISOES.md`
- Registro cronológico: data, decisão, motivo, alternativas descartadas
- Seção "Bloqueios" para diagnósticos de problemas travados
- Comece com as decisões de arquitetura

`docs/SUGESTOES.md`
- Ideias, melhorias e funcionalidades que o agente identificar fora do escopo do MVP: o quê, por quê, esforço estimado (P/M/G)
- Registrar sempre, implementar nunca sem aprovação. Comece com as sugestões que surgirem ao planejar

`CLAUDE.md` (raiz) — regras que todo chat futuro lê. Máximo 60 linhas:
- Uma linha sobre o projeto + referência a `docs/00-VISAO.md`
- Comandos: instalar, rodar, testar, lint, build
- Convenções: linguagem, estilo, nomes, formato de commit
- Regra de módulo: "Cada chat implementa um único módulo. Leia `docs/modulos/<módulo>.md` antes de qualquer alteração. Não edite arquivos fora dos 'Arquivos que este módulo é dono' sem propor mudança de contrato."
- Regra de contexto: "Registre decisões em `docs/DECISOES.md`. Atualize `docs/PROGRESSO.md` ao terminar. Nunca guarde estado só na conversa."
- Regra de alicerces: "A seção ALICERCES de `PROCESSO.md` é requisito de todo módulo. Item que não se aplica é justificado em `docs/DECISOES.md`, nunca ignorado."
- Autonomia: o nível escolhido, o teto de gasto, e as listas verde, amarelo e vermelho do CONTRATO DE AUTONOMIA copiadas na íntegra (não referenciadas)
- Revisor: qual ferramenta faz a revisão, como ela recebe o diff, onde os achados são salvos
- Regra de segurança: nunca colocar chaves no código; usar `.env`; `.env` no `.gitignore`

**Passo 3 — Regras de modularização.** Siga ao definir os módulos:

1. `M00-base` é sempre o primeiro: scaffold, dependências, configuração, banco/migrations iniciais, estrutura de pastas, lint e testes rodando, `.env.example`, README mínimo, e os alicerces de infraestrutura (Segurança, Dados, Confiabilidade, Qualidade e Operação da seção ALICERCES). Nenhuma funcionalidade de negócio.
2. Cada módulo deve ser concluível em 1 a 3 sessões. Se estimar mais, divida.
3. Cada módulo é dono de pastas/arquivos específicos. Dois módulos nunca são donos do mesmo arquivo.
4. Um módulo só depende de módulos anteriores na ordem. Sem dependência circular.
5. Cada módulo tem critérios de aceite verificáveis por alguém que não leu o código.
6. Se dois módulos precisam conversar, o contrato entre eles é escrito em `docs/02-CONTRATOS.md` antes de qualquer um dos dois começar.
7. UI e lógica da mesma funcionalidade ficam no mesmo módulo se for pequeno; separadas se for grande.
8. O último módulo é sempre `Mzz-integracao`: fluxo ponta a ponta, testes de integração, deploy.
9. Todo critério de aceite nasce com um verificador que o agente consegue rodar sozinho: teste automatizado quando possível; quando não, um roteiro executável (script que sobe a aplicação e faz as chamadas). Teste humano é a exceção, com justificativa. Sem verificador, o ciclo autônomo não fecha e o usuário vira testador.

**Modelo de `docs/modulos/Mxx-nome.md`:**

```
# Mxx — Nome do módulo
Status: pendente
Tamanho: P/M/G · Sessões estimadas: N · Modelo sugerido: forte/leve

## Objetivo
[1 a 3 linhas]

## Escopo
Inclui: ...
Não inclui: ...

## Depende de
[Módulos e itens específicos de docs/02-CONTRATOS.md que consome]

## Entrega para outros módulos
[Itens de docs/02-CONTRATOS.md que este módulo implementa]

## Arquivos que este módulo é dono
[Caminhos]

## Alicerces aplicáveis
[Itens da seção ALICERCES que este módulo precisa cumprir — cada um vira critério de aceite abaixo]

## Passos de implementação
[5 a 12 passos ordenados, cada um testável]

## Critérios de aceite
- [ ] ... → verificado por: [teste automatizado <nome> / roteiro executável <script> / teste humano (por quê)]
- [ ] ...

## Como testar
[Comandos que o agente roda sozinho; roteiro manual só para o que não dá para automatizar]

## Riscos e dúvidas
[...]

## Revisão
(preenchido durante a execução)
- Rodada 1: N achados (alto/médio/baixo), corrigidos: ...
- Veredito final do revisor:

## Roteiro de teste humano de 5 minutos
(preenchido ao chegar em `pronto para teste`)
1. Faça ... → deve acontecer ...
2. ...

## Feedback humano
(preenchido após o teste do usuário; cada item é tratado pelo ciclo normal)
- [ ] ...

## Relatório de conclusão
(preenchido pelo chat que implementar)
- O que foi feito:
- Desvios do plano e por quê:
- Pendências deixadas:
- Como verificar:
```

**Passo 4 — Encerramento.**
Apresente um resumo de até 25 linhas: stack, número de módulos, ordem, estimativa total de sessões, os 3 maiores riscos, e até 3 recomendações onde você faria diferente do que foi pedido (com motivo e impacto). Depois escreva exatamente: "Pacote de Planejamento pronto para revisão. Não iniciarei implementação até aprovação." — e pare.

---

## FASE 2 — Revisão e aprovação (para você)

Leia nesta ordem: `00-VISAO` → `03-PLANO-DE-MODULOS` → `02-CONTRATOS` → `01-ARQUITETURA`. Os arquivos de módulo você lê quando for abrir cada chat.

Checklist de aprovação:

- [ ] O MVP descrito é o que eu quero, nem mais nem menos?
- [ ] Os casos de uso cobrem cada item do escopo, incluindo o que acontece quando dá errado?
- [ ] Cada módulo tem critérios de aceite que eu entendo sem ser programadora?
- [ ] Nenhum módulo estimado em mais de 3 sessões?
- [ ] O fluxo crítico do produto (ex.: cobrança) está descrito passo a passo em `01-ARQUITETURA`?
- [ ] As integrações externas têm risco registrado e, se possível, plano B?
- [ ] Os contratos cobrem tudo que dois módulos precisam trocar?
- [ ] Cada alicerce tem uma linha em `01-ARQUITETURA` dizendo como será atendido (ou por que não se aplica)?

Para pedir ajustes, no mesmo chat da Fase 1:
"Ajuste o pacote: [mudanças]. Atualize todos os arquivos afetados e me mostre o que mudou."

Quando estiver satisfeita:
"Aprovado. Faça o commit do Pacote de Planejamento com a mensagem `docs: pacote de planejamento v1` e encerre."
Feche o chat. A Fase 1 acabou.

---

## FASE 3 — Execução por módulos (um chat por módulo, ciclo autônomo)

### Prompt de início de módulo (para você — cole em um chat novo)

```
Leia CLAUDE.md, docs/02-CONTRATOS.md, docs/PROGRESSO.md e
docs/modulos/Mxx-nome.md. Depois leia em PROCESSO.md apenas as seções
"Instruções para o agente — Fase 3" e "Protocolo do revisor", e siga-as.
Você vai implementar SOMENTE o módulo Mxx, no nível de autonomia
definido no CLAUDE.md.
```

### Instruções para o agente — Fase 3

Você trabalha dentro do CONTRATO DE AUTONOMIA: tudo que é verde você faz sem perguntar; amarelo você faz e registra; vermelho você nunca faz sozinho. O objetivo é chegar ao status `pronto para teste` sem precisar do usuário, salvo nas paradas obrigatórias.

1. **Entendimento.** Em até 10 linhas: o que o módulo entrega, de quem depende, quais arquivos vai tocar. Verifique em `docs/PROGRESSO.md` que as dependências estão `pronto para teste` ou `concluído`; se não estiverem, pare e avise. Se o próprio módulo estiver `em andamento`, retome pelas "Pendências deixadas" — não refaça o que já está feito.
2. **Plano de execução.** Reescreva os "Passos de implementação" do arquivo do módulo ajustados ao código real, cada passo com o teste que prova que ele ficou pronto. Em nível `autônomo`, siga direto. Em nível `supervisionado`, aguarde "ok".
3. **Ciclo por passo.** Para cada passo: implemente → rode o teste do passo → falhou, corrija (a regra dos 3 erros vale por erro) → passou, commit `Mxx: <o que o passo fez>`. Nunca acumule 3 passos sem commit.
4. **Ciclo de módulo**, quando todos os passos passaram:
   - Rode a suíte completa, lint e build. Corrija até passar.
   - Execute cada critério de aceite pelo verificador definido no arquivo do módulo (teste automatizado ou roteiro executável). Marque só o que passou de verdade.
   - Acione o revisor conforme o "Protocolo do revisor". Corrija achados `alto` e `médio`; `baixo` vai para `docs/SUGESTOES.md`. Reenvie. Máximo 3 rodadas.
   - Registre em `docs/DECISOES.md`: "Mxx revisão rodada N: X achados, Y corrigidos, Z discordâncias".
5. **Limites (continuam valendo mesmo em modo autônomo):**
   - Arquivo fora dos "Arquivos que este módulo é dono": não edite. Precisou, escreva uma **Proposta de mudança de contrato** (o que muda em `docs/02-CONTRATOS.md`, por quê, quais módulos são afetados), pare e aguarde.
   - Dependência nova é amarelo: instale, registre motivo e versão em `docs/DECISOES.md`, siga.
   - Não "aproveite para melhorar" código de outros módulos. Ideias vão para `docs/SUGESTOES.md` em 2 linhas.
   - Regra dos 3 erros: mesmo problema falhando 3 vezes → pare, escreva o diagnóstico em `docs/DECISOES.md` (seção "Bloqueios") com o que tentou e as alternativas, e devolva a decisão ao usuário.
   - Teto de gasto do `CLAUDE.md` atingido → pare e avise, com o gasto acumulado.
6. **Entrega para teste humano**, quando o revisor aprovou ou as 3 rodadas acabaram:
   - Preencha o "Relatório de conclusão" no arquivo do módulo, incluindo o que foi verificado automaticamente e o que o revisor apontou.
   - Escreva o "Roteiro de teste humano de 5 minutos": o que o usuário faz na tela ou na API para ver o módulo funcionando, passo a passo, com o resultado esperado de cada passo.
   - Atualize `docs/PROGRESSO.md` (status `pronto para teste` + data). Commit: `Mxx: pronto para teste`.
   - Diga: "Módulo Mxx pronto para teste. Roteiro em docs/modulos/Mxx-nome.md. Próximo na ordem: Myy." — e pare.
7. **Feedback humano.** Quando o usuário voltar com o resultado do teste, registre cada item na seção "Feedback humano" do arquivo do módulo e trate cada um pelo mesmo ciclo (passos 3 e 4). Tudo resolvido → status `concluído`, commit `Mxx: concluído`.

### Protocolo do revisor (confronto)

O revisor é um segundo agente que tenta quebrar o que o implementador fez. Serve para pegar o que o implementador não enxerga por estar dentro do problema. Quanto mais diferente o revisor (outro modelo, outro fornecedor), mais erros diferentes ele encontra.

**Quem pode ser o revisor**, na ordem de preferência definida no formulário da ideia:
1. Agente de outro fornecedor, com acesso à pasta do projeto ou recebendo o diff colado
2. Segunda sessão ou subagente do mesmo agente, com contexto limpo
3. Ninguém disponível: o implementador abre um chat novo, com contexto limpo, e faz a revisão com o mesmo prompt. Pior que um segundo modelo, melhor que nada.

**O que o revisor recebe:** `docs/modulos/Mxx-nome.md`, `docs/02-CONTRATOS.md`, a seção ALICERCES de `PROCESSO.md`, e o diff do módulo (ou acesso ao repositório e o intervalo de commits).

**O que o revisor faz:**
- Não edita código. Só encontra e descreve.
- Confere critério por critério de aceite, contrato por contrato, alicerce por alicerce (segurança em primeiro lugar).
- Procura casos de borda: entrada vazia, enorme, repetida, maliciosa; falha da API externa; usuário sem permissão; duas requisições ao mesmo tempo.
- Roda os testes, se tiver acesso, e tenta escrever um teste que quebre o código.

**O que o revisor devolve**, em formato fixo, um achado por linha:

```
[alto|médio|baixo] arquivo:linha — problema — como reproduzir — correção sugerida
```

`alto` = quebra contrato, alicerce ou critério de aceite. `médio` = funciona, mas vai quebrar em produção ou em caso de borda. `baixo` = qualidade, clareza, oportunidade. Nenhum achado alto ou médio → "Aprovado sem ressalvas", seguido da lista do que testou.

**Prompt do revisor (cole no agente revisor):**

```
Você é o revisor do módulo Mxx de um projeto. Não edite nada.
Leia docs/modulos/Mxx-nome.md, docs/02-CONTRATOS.md e a seção ALICERCES
de PROCESSO.md. Depois leia o diff do módulo [ou: os commits de <a> até <b>].
Tente quebrar o que foi feito: critérios de aceite, contratos, alicerces
(segurança primeiro), casos de borda. Rode os testes se puder.
Devolva só a lista de achados, um por linha, no formato:
[alto|médio|baixo] arquivo:linha — problema — como reproduzir — correção sugerida
Se não houver achado alto ou médio, escreva "Aprovado sem ressalvas" e
liste o que você testou.
```

**Ciclo:** implementador corrige → reenvia → revisor confere só o que mudou e o que ficou aberto. Máximo 3 rodadas. Discordância técnica que sobrevive às 3 rodadas vai para o usuário com os dois argumentos em 5 linhas cada.

### Ritmo de sessão (para você)

Em modo autônomo, o seu trabalho por módulo cai para três momentos:

- **Abrir:** chat novo → prompt de módulo. Nada mais até o agente parar.
- **Parada obrigatória:** o agente só te chama para vermelho (contrato, ação irreversível, gasto real), regra dos 3 erros, ou discordância com o revisor. Decida, e ele segue.
- **Testar:** quando aparecer `pronto para teste`, siga o roteiro de 5 minutos. Anote o que não ficou bom em frases curtas ("o botão X não deu retorno", "o saldo não atualizou") e mande de uma vez. O agente trata a lista e marca `concluído`.

Enquanto você testa um módulo, o próximo já pode começar em outro chat, se não depender do que você está testando.

Sinais de que a sessão está queimando cota:

- O agente resume o que já fez em vez de agir → contexto cheio; peça para registrar o estado e abra chat novo
- Loop de tentativa e erro no mesmo problema → a regra dos 3 erros deveria ter parado; interrompa e pergunte por que não parou
- Revisão passando de 3 rodadas → interrompa; ou o revisor está exigindo fora do escopo, ou o módulo precisa ser dividido

Chats em paralelo só para módulos que `03-PLANO-DE-MODULOS.md` marca como independentes e que não compartilham arquivos.

---

## FASE 4 — Integração e QA

### Prompt (para você — chat novo, após todos os módulos concluídos)

```
Leia CLAUDE.md, docs/00-VISAO.md, docs/01-ARQUITETURA.md,
docs/02-CONTRATOS.md e docs/PROGRESSO.md. Depois leia em PROCESSO.md
apenas a seção "Instruções para o agente — Fase 4" e siga-a.
```

### Instruções para o agente — Fase 4

1. Confirme que todos os módulos estão `concluído`. Leia o "Relatório de conclusão" de cada um e consolide todas as "Pendências deixadas" em uma tabela única.
2. Rode a suíte completa de testes e o build. Liste as falhas.
3. Percorra cada fluxo principal de `docs/01-ARQUITETURA.md` de ponta a ponta — teste automatizado quando possível, roteiro manual quando não. Registre o que quebra.
4. Verifique a seção ALICERCES de `PROCESSO.md` item por item e marque cada um como `atendido | não atendido | não se aplica (motivo)`. Item não atendido entra na lista de problemas como `bloqueia MVP`.
5. Em nível `autônomo`, corrija primeiro tudo que é `bloqueia MVP` pelo mesmo ciclo da Fase 3 (testes, revisor, até 3 rodadas), respeitando o vermelho do CONTRATO DE AUTONOMIA. Depois apresente a lista do que sobrou, classificada em `bloqueia MVP | importante | cosmético`, e aguarde a priorização do usuário. Em nível `supervisionado`, apresente a lista completa antes de corrigir.
6. Corrija apenas problemas de integração (módulos que não conversam como o contrato previa). Bug interno de um módulo volta para um chat daquele módulo, com a referência do problema.
7. Entregue: checklist de deploy, `.env.example` completo, README com "como rodar em 5 minutos", e `docs/PROGRESSO.md` atualizado com "MVP: pronto / não pronto" e o que falta.
8. Leia `docs/SUGESTOES.md` e apresente as 5 sugestões de maior valor para a próxima versão, com esforço estimado, para o usuário decidir o que entra na v2.

---

## Guia de modelo por tarefa (para você)

| Tarefa | Modelo |
|---|---|
| Fase 1 — arquitetura, contratos, plano | O mais forte disponível |
| M00-base — scaffold | Leve |
| Módulos com lógica de negócio, cobrança, filas, integrações externas | Forte |
| CRUD simples, telas de formulário, testes de módulo pronto, ajuste visual | Leve |
| Bug que o leve não resolveu em 2 tentativas | Troque para o forte no mesmo chat |
| Fase 4 — integração | Forte |
| Revisor (confronto) | Forte, e de preferência um modelo diferente do implementador; outro fornecedor se tiver |

Regra prática: **forte para decidir, leve para repetir o que já foi decidido.**

---

## Cronograma padrão (para você — ajuste ao projeto)

| Etapa | Sessões | Observação |
|---|---|---|
| Fase 0 | — | Você, 30 min |
| Fase 1 | 1–2 | Perguntas + pacote. Não aceite módulo "G" sem dividir |
| Fase 2 | — | Você, cerca de 1 hora de leitura |
| M00-base | 1 | |
| Módulos P | 1 cada | |
| Módulos M | 2 cada | |
| Módulos G | 3 cada, ou dividir | |
| Fase 4 | 1–2 | |

Exemplo: app com M00 + 2 módulos P + 2 M + 1 G + integração ≈ 13 sessões. Distribua ao longo da semana em vez de concentrar em um dia: bater no limite semanal com o projeto pela metade custa mais do que esperar.

---

## Exemplo de decomposição (referência)

Ideia: plataforma que gera vídeos a partir de um enredo, com créditos pré-pagos.

| ID | Módulo | Depende de | Tamanho |
|---|---|---|---|
| M00 | Base: scaffold, banco, `.env`, lint/testes | — | P |
| M01 | Usuários e autenticação | M00 | P |
| M02 | Créditos e cobrança: saldo, compra, débito, webhook do pagamento | M01 | M |
| M03 | Roteiro: recebe ideia → gera enredo estruturado com LLM | M01 | M |
| M04a | Fila de jobs de vídeo: estados, retentativa, status | M02, M03 | M |
| M04b | Provedor de vídeo: integração, upload, callback | M04a | M |
| M05 | Painel do usuário: histórico, saldo, download | M02, M04b | M |
| M06 | Integração e deploy | todos | M |

Contratos críticos: `Job` (payload e estados), `Credito.debitar(usuario, valor, motivo)`, evento `video.concluido`. Escritos e aprovados antes de M02, M03 e M04a começarem.

---

## Manutenção do processo (para você)

Ao fim de cada projeto, pergunte no chat da Fase 4:
"Que regra deste PROCESSO.md você teria mudado para este projeto sair melhor?"
Atualize este arquivo. Ele é o seu ativo mais reutilizável.
