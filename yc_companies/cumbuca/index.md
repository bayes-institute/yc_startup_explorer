# Cumbuca · Infraestrutura Pix e Open Finance regulada

**URL:** https://www.cumbuca.com
**Description:** Acesso regulado ao Open Finance Brasil. Proxy regulado pelo BACEN: sua infraestrutura, nossa licença. Sem intermediário, sem lock-in.

---

## A sua infraestrutura Pix,
construída na nossa licença.

Acesso regulado ao Open Finance brasileiro sem precisar da sua própria licença e sem intermediários entre a sua stack e o BACEN. Um proxy regulado, a camada fina que empresas usam para escalar.

Entre em contato
→
Relatório de escala

### Sua infraestrutura. Nossa licença.
Uma única camada entre você e o ecossistema regulado.

Hoje, todo acesso regulado ao Pix e ao Open Finance passa por um bloco pesado, abstrações, dados da sua operação indo para o provedor, suporte terceirizado. A Cumbuca colapsa tudo isso em uma única fatia fina, um proxy regulado, transparente, que fala direto com o ecossistema.

01
Sua infraestrutura
02
Cumbuca · proxy regulado
03
Ecossistema regulado

### Acesso direto. Zero lock-in. Propriedade total.

Cumbuca fica entre a sua infraestrutura e o ecossistema regulado, traduzindo requisições assinadas (mTLS · JWS) nos dois sentidos, sem abstrair, sem armazenar, sem mediar.

#### Acesso direto

Mapeamento 1:1 para as APIs de Open Finance. Cada endpoint, cada parâmetro. Não é um wrapper, é um proxy transparente.

#### Zero lock-in

Quando você obtiver sua própria licença, basta trocar os certificados. Sua infraestrutura não muda. Nem uma linha de código.

#### Propriedade total

Você é dono da sua infraestrutura, dos fluxos de dados e da lógica de integração. A gente entra só com a ponte regulatória.

### Acesso regulado ao Open Finance. Direto ao ecossistema, na nossa licença.

Instituição de Pagamento regulamentada pelo Banco Central, respaldada por Y Combinator (S21) e Lightspeed. Três frentes de produto, um único proxy, sem camada de tradução no meio.

#### Iniciação de Pagamentos

Inicie Pix via Open Finance com acesso direto ao ecossistema regulado. Cobrança, sweeping, Pix Automático, todas as modalidades, mesmo contrato.

POST
/pix/payments
POST
/recurring-payments
GET
/consents

#### Dados de Open Finance

Acesso 1:1 a dados de conta, cartões, crédito, investimentos e câmbio via consentimento. 1:1 com os endpoints oficiais, sem camada de tradução.

GET
/accounts
GET
/credit-cards-accounts
GET
/investments

#### SCR Raw Data

Acesso exclusivo aos dados brutos do Sistema de Informações de Crédito do Banco Central. Direto da fonte, sem intermediário, sem camada de abstração.

### Mesmo payload. Mesma resposta. Só a URL muda.

O proxy é de camada 7. Você assina com as suas chaves, envia para o endpoint Cumbuca, e a gente reassina com os certificados regulatórios. A semântica da chamada permanece idêntica à API oficial.

### 8,2 milhões de consentimentos ativos.

Em janeiro somávamos cerca de 600 mil consentimentos ativos. Hoje são 8,2 M, adicionando centenas de milhares a cada semana. É o ritmo mais acelerado entre todos os ITPs do Open Finance Brasil.

### Arquitetura calibrada para carga real.

Construído sobre Erlang/OTP, a mesma tecnologia por trás do telecom mundial. Sem ponto único de falha, processos auto-regenerativos, escala horizontal por adição de nós. O proxy roda dentro do mesmo envelope operacional que o cliente vai encontrar em produção.

#### Fundação Erlang/OTP

A mesma tecnologia que roda as switches de telecom. Processos auto-regenerativos, escalabilidade horizontal por adição de nós, sem ponto único de falha interno.

#### Infraestrutura enterprise

Deploy multi-AZ com failover automático. Replicação near real-time entre zonas. Hot-upgrades sem downtime. Cobertura completa de observabilidade: métricas, traces, logs assinados.

### Sua infra. Do seu jeito.

Somos agnósticos à infraestrutura. O valor está no acesso regulado ao ecossistema, não na infraestrutura que o utiliza. Escolha o caminho que combina com o seu time e o seu prazo.

#### Construa do zero

Ideal para: times de engenharia robustos que querem controle total.

#### Use infraestrutura pré-pronta

Ideal para: times que querem velocidade e podem evoluir para custom depois.

### O que isso significa para a sua operação.

#### Custos que não escalam proibitivamente

Processe pagamentos direto no ecossistema regulado. Sem markup por transação de intermediário. Acesso direto significa economia direta.

#### Produção em semanas, não anos

Licenciar uma IP leva 24–36 meses. Com infra pré-pronta você entra ao vivo em semanas; construindo do zero, em meses. Os dois caminhos pulam a fila.

#### Propriedade total dos dados

Suas chaves criptográficas, seus fluxos, seus dados. Garantia contratual de não-acesso comercial. A Cumbuca não vende, não analisa e não compartilha seus dados.

#### Dados brutos para motores próprios

Acesso 1:1 ao Open Finance, com transações e operações de crédito completas. Para os seus próprios motores de underwriting, enriquecimento e analytics.

#### Plataforma à prova do futuro

Cada nova capacidade do ecossistema sobe no mesmo proxy: Pix Automático, Pix por Aproximação, Smart Pix, dados de conta, investimentos, cartões.

#### Rota de saída pré-definida

Quando você obtiver a sua própria licença, a transição é só uma troca de certificados. Zero mudança de infraestrutura. Zero reescrita de código.

### Cobertura que acompanha o crescimento.

### Conte sobre seu caso de uso.

Voltamos em até um dia útil, com um engenheiro sênior no loop desde o primeiro email. Não passa por SDR. Não passa por vendas.

Entre em contato
→
Ver relatório de escala

---
## Images

![PYMNTS](images/03_pymnts-white.svg)
![PYMNTS](images/04_pymnts-white.svg)
![Cumbuca](images/05_cumbuca-white.svg)
![Retail Banker International](images/06_rbi-white.svg)
![Retail Banker International](images/07_rbi-white.svg)
![The Paypers](images/08_thepaypers-white.svg)
