# C1 — Avaliação RAGAS

## Configuração

- **Evaluator:** `gpt-5-nano`
- **Embedding:** `gemini-embedding-001`
- **Ragas:** `0.4.3`
- **Dataset:** `Golden Dataset v1.0`
- **Métricas:** Context Precision, Context Recall, Faithfulness, Answer Relevancy

---

# Q055

## Pergunta

Quanto tempo leva para criar um novo acesso?

## Resposta gerada

Com base no contexto fornecido, o prazo máximo para a solicitação do tipo "Novo Acesso" é de **2 dias úteis** (considerando solicitações completas e devidamente aprovadas).

## Contexto recuperado

### Contexto 1

## **7\. Implementação**

Após aprovação, a equipe responsável executará a configuração solicitada.

As atividades poderão incluir:

* criação de usuários;  
* inclusão em grupos;  
* atribuição de permissões;  
* ativação de MFA;  
* criação de contas administrativas.

Após conclusão, o chamado será atualizado no sistema.

## **8\. Níveis de Serviço (SLA)**

Os prazos abaixo consideram solicitações completas e devidamente aprovadas.

| Tipo de Solicitação | Prazo Máximo |
| :---- | :---- |
| Reset de Senha | 4 horas úteis |
| Desbloqueio de Conta | 4 horas úteis |
| Novo Acesso | 2 dias úteis |
| Alteração de Perfil | 2 dias úteis |
| Remoção de Acesso | 1 dia útil |
| Acesso Temporário | 2 dias úteis |
| Acesso Privilegiado | 5 dias úteis |

Demandas de alta complexidade poderão exigir prazo adicional.

## **9\. Acompanhamento**

O solicitante poderá acompanhar o chamado diretamente pelo Helm Service Desk.

Serão disponibilizadas informações como:

* número do chamado;  
* responsável atual;  
* status;  
* aprovações pendentes;  
* histórico de atividades;  
* comentários registrados.

## **10\. Cancelamento**

Chamados poderão ser cancelados:

* pelo solicitante;  
* pelo gestor responsável;  
* pela equipe de Tecnologia da Informação.

O cancelamento poderá ocorrer quando:

* a demanda deixar de ser necessária;  
* forem identificadas informações inconsistentes;  
* não houver retorno do solicitante após solicitação de esclarecimentos.

## **7\. Alteração de Perfil de Acesso**

### **7.1 Mudança de Função**

Mudanças de cargo ou área poderão resultar em revisão dos acessos concedidos.

### **7.2 Promoções**

Promoções não garantem manutenção automática dos acessos anteriormente concedidos.

Todos os privilégios deverão ser reavaliados conforme a nova função.

### **7.3 Transferências Internas**

Em transferências internas, os acessos incompatíveis com a nova posição deverão ser removidos.

## **8\. Revisão Periódica de Acessos**

### **8.1 Revisão Trimestral**

A Helm Tech realizará revisões trimestrais dos acessos corporativos.

### **8.2 Responsabilidades**

Os gestores e proprietários dos sistemas deverão validar:

* necessidade do acesso;  
* nível de privilégio;  
* aderência à função exercida.

### **8.3 Correções**

Acessos considerados inadequados deverão ser removidos ou ajustados imediatamente após a revisão.

## **9\. Contas Inativas**

### **9.1 Definição**

Serão consideradas inativas as contas sem utilização por período superior a 90 dias consecutivos.

### **9.2 Bloqueio**

Contas inativas poderão ser bloqueadas automaticamente pela área de Tecnologia da Informação.

### **9.3 Reativação**

A reativação dependerá de solicitação formal registrada no Helm Service Desk e validação das áreas responsáveis.

## **5\. Solicitação de Acessos**

### **5.1 Novas Contratações**

Durante o processo de admissão, a área de Recursos Humanos poderá iniciar solicitações de acesso necessárias para integração do colaborador.

### **5.2 Solicitações Operacionais**

Solicitações adicionais deverão ser realizadas pelo gestor imediato do colaborador por meio do Helm Service Desk (HSD).

### **5.3 Justificativa**

Toda solicitação deverá conter justificativa de negócio compatível com as atividades que serão executadas pelo usuário.

## **6\. Aprovação de Acessos**

### **6.1 Fluxo de Aprovação**

A concessão de acesso dependerá das aprovações aplicáveis:

* gestor responsável pela área;  
* proprietário do sistema (System Owner);  
* equipe de Tecnologia da Informação, quando necessário.

### **6.2 Acessos Sensíveis**

Solicitações envolvendo informações confidenciais ou restritas poderão exigir aprovações adicionais da área de Segurança da Informação.

### **6.3 Acessos Temporários**

Acessos temporários deverão possuir prazo de validade definido no momento da aprovação.

Ao término do prazo, o acesso será automaticamente removido ou revisado.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 33.75s |
| Context Recall | 1.0000 | 27.54s |
| Faithfulness | 1.0000 | 65.20s |
| Answer Relevancy | 0.8421 | 77.26s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q056

## Pergunta

Preciso acessar um sistema que não faz parte das minhas atividades atuais. Como proceder?

## Resposta gerada

Com base na política da Helm Tech, o objetivo da concessão de acessos é garantir que eles sejam compatíveis com as responsabilidades desempenhadas pelos usuários, reduzindo riscos relacionados a acessos indevidos. 

Para solicitar um acesso, você deve seguir o processo de solicitação abrindo um chamado no **Helm Service Desk**, preenchendo a justificativa de negócio e informando as demais informações obrigatórias (como o sistema desejado e o perfil). 

No entanto, vale destacar que no fluxo de aprovação o gestor responsável deverá validar a necessidade do acesso, a compatibilidade com as atividades desempenhadas e a aderência às suas responsabilidades.

## Contexto recuperado

### Contexto 1

# **P06 – Política de Acesso a Sistemas e Gestão de Credenciais**

## **1\. Objetivo**

Esta política estabelece as diretrizes para concessão, alteração, revisão e revogação de acessos aos sistemas corporativos da Helm Tech.

O objetivo é garantir que os acessos sejam concedidos de forma controlada, segura e compatível com as responsabilidades desempenhadas pelos usuários, reduzindo riscos relacionados a acessos indevidos, vazamentos de informações e incidentes de segurança.

## **2\. Escopo**

Esta política aplica-se a:

* colaboradores efetivos;  
* estagiários;  
* terceiros;  
* fornecedores;  
* consultores;  
* parceiros com acesso aos sistemas corporativos.

As diretrizes previstas neste documento abrangem todos os sistemas, aplicações, plataformas, ambientes em nuvem, bancos de dados e demais recursos tecnológicos utilizados pela Helm Tech.

## **7\. Alteração de Perfil de Acesso**

### **7.1 Mudança de Função**

Mudanças de cargo ou área poderão resultar em revisão dos acessos concedidos.

### **7.2 Promoções**

Promoções não garantem manutenção automática dos acessos anteriormente concedidos.

Todos os privilégios deverão ser reavaliados conforme a nova função.

### **7.3 Transferências Internas**

Em transferências internas, os acessos incompatíveis com a nova posição deverão ser removidos.

## **8\. Revisão Periódica de Acessos**

### **8.1 Revisão Trimestral**

A Helm Tech realizará revisões trimestrais dos acessos corporativos.

### **8.2 Responsabilidades**

Os gestores e proprietários dos sistemas deverão validar:

* necessidade do acesso;  
* nível de privilégio;  
* aderência à função exercida.

### **8.3 Correções**

Acessos considerados inadequados deverão ser removidos ou ajustados imediatamente após a revisão.

## **9\. Contas Inativas**

### **9.1 Definição**

Serão consideradas inativas as contas sem utilização por período superior a 90 dias consecutivos.

### **9.2 Bloqueio**

Contas inativas poderão ser bloqueadas automaticamente pela área de Tecnologia da Informação.

### **9.3 Reativação**

A reativação dependerá de solicitação formal registrada no Helm Service Desk e validação das áreas responsáveis.

## **5\. Processo de Solicitação**

### **5.1 Abertura do Chamado**

O solicitante deverá:

1. acessar o Helm Service Desk;  
2. selecionar a categoria adequada;  
3. informar o sistema desejado;  
4. preencher a justificativa de negócio;  
5. informar prazo necessário, quando aplicável;  
6. anexar documentos complementares, caso necessário.

### **5.2 Informações Obrigatórias**

Toda solicitação deverá conter:

* nome do usuário que receberá o acesso;  
* sistema solicitado;  
* perfil desejado;  
* justificativa;  
* gestor responsável.

Solicitações incompletas poderão ser devolvidas para correção.

## **6\. Fluxo de Aprovação**

### **6.1 Aprovação do Gestor**

O gestor responsável deverá validar:

* necessidade do acesso;  
* compatibilidade com as atividades desempenhadas;  
* aderência às responsabilidades do usuário.

### **6.2 Aprovação do Proprietário do Sistema**

Quando aplicável, o proprietário do sistema deverá aprovar:

* perfil solicitado;  
* nível de privilégio;  
* acesso às informações contidas no sistema.

### **6.3 Segurança da Informação**

Solicitações relacionadas a:

* acessos privilegiados;  
* informações restritas;  
* ambientes críticos;

poderão exigir aprovação adicional da área de Segurança da Informação.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 27.09s |
| Context Recall | 1.0000 | 28.69s |
| Faithfulness | 0.6667 | 70.76s |
| Answer Relevancy | 0.6994 | 72.86s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q076

## Pergunta

Posso pedir reembolso de estacionamento?

## Resposta gerada

Sim. De acordo com o contexto da Helm Tech, estacionamentos são considerados despesas elegíveis na categoria de transporte, desde que estejam relacionados a atividades profissionais previamente autorizadas.

## Contexto recuperado

### Contexto 1

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

# **P08 – Política de Reembolso de Despesas**

## **1\. Objetivo**

Esta política estabelece as diretrizes para solicitação, aprovação e reembolso de despesas corporativas realizadas por colaboradores da Helm Tech no exercício de suas atividades profissionais.

O objetivo é garantir o uso adequado dos recursos financeiros da empresa, promovendo transparência, rastreabilidade e conformidade na gestão das despesas corporativas.

## **2\. Escopo**

Esta política aplica-se a todos os colaboradores efetivos da Helm Tech autorizados a realizar despesas em nome da empresa.

As diretrizes previstas neste documento abrangem despesas relacionadas a:

* viagens corporativas;  
* reuniões com clientes;  
* eventos profissionais;  
* representação institucional;  
* atividades previamente autorizadas pela liderança.

## **3\. Princípios Gerais**

As despesas corporativas deverão:

* possuir finalidade profissional legítima;  
* estar relacionadas às atividades da empresa;  
* ser registradas no sistema oficial de reembolsos;  
* possuir documentação comprobatória adequada;  
* respeitar os limites estabelecidos nesta política.

Despesas pessoais não serão reembolsadas em nenhuma circunstância.

## **9\. Fluxo de Aprovação**

### **9.1 Etapas**

O processo seguirá as seguintes etapas:

1. registro da despesa pelo colaborador;  
2. validação do gestor responsável;  
3. análise financeira;  
4. aprovação final;  
5. pagamento do reembolso.

### **9.2 Ajustes e Correções**

A área Financeira poderá solicitar informações complementares ou devolução da solicitação para correção.

## **10\. Pagamento**

### **10.1 Prazo**

O pagamento do reembolso será realizado em até:

**10 dias úteis após aprovação final da solicitação.**

### **10.2 Forma de Pagamento**

Os valores serão creditados juntamente com a folha de pagamento ou por meio do processo financeiro definido pela empresa.

## **11\. Auditoria e Conformidade**

A Helm Tech poderá realizar auditorias periódicas para verificar:

* conformidade das despesas;  
* autenticidade dos comprovantes;  
* aderência aos limites estabelecidos;  
* utilização adequada dos recursos corporativos.

Solicitações poderão ser revisadas mesmo após aprovação.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 24.17s |
| Context Recall | 1.0000 | 25.74s |
| Faithfulness | 0.6667 | 64.53s |
| Answer Relevancy | 0.6739 | 73.15s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q077

## Pergunta

Posso utilizar meu veículo particular para atividades da empresa?

## Resposta gerada

Sim, o uso de veículo próprio poderá ser autorizado para deslocamentos corporativos. 

Nesses casos, será aplicado um reembolso de **R$ 1,20 por quilômetro rodado**, e o colaborador deverá informar:
* origem;
* destino;
* quilometragem percorrida;
* finalidade da viagem.

## Contexto recuperado

### Contexto 1

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

## **10\. Trabalho Remoto e Internacional**

### **10.1 Trabalho Remoto**

Os equipamentos corporativos poderão ser utilizados em regime remoto, observadas as diretrizes previstas nas políticas da empresa.

### **10.2 Trabalho Internacional**

A utilização dos equipamentos corporativos fora do território nacional dependerá de aprovação prévia do gestor responsável e da área de Tecnologia da Informação.

### **10.3 Segurança**

Durante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos.

## **11\. Perda, Roubo e Furto**

### **11.1 Comunicação Imediata**

Situações de perda, roubo ou furto deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk.

### **11.2 Boletim de Ocorrência**

Nos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente.

### **11.3 Bloqueio de Acessos**

A empresa poderá bloquear acessos corporativos e adotar medidas de proteção dos dados armazenados no equipamento.

## **15\. Prestação de Contas**

### **15.1 Registro de Despesas**

Todas as despesas elegíveis deverão ser registradas no Helm Expense Manager (HEM).

### **15.2 Comprovantes**

O colaborador deverá anexar os comprovantes exigidos pela Política de Reembolso de Despesas (P08).

### **15.3 Regularização**

Diferenças entre valores adiantados e despesas efetivamente realizadas deverão ser regularizadas conforme orientação da área Financeira.

## **16\. Responsabilidades**

### **Do Colaborador**

* planejar adequadamente a viagem;  
* utilizar recursos corporativos de forma responsável;  
* manter documentação válida;  
* registrar despesas corretamente;  
* prestar contas nos prazos estabelecidos.

### **Do Gestor**

* avaliar a necessidade da viagem;  
* aprovar deslocamentos compatíveis com os objetivos da área;  
* acompanhar resultados obtidos.

### **Da Área Financeira**

* processar adiantamentos;  
* validar prestações de contas;  
* analisar despesas registradas.

## **17\. Disposições Finais**

17.1. Esta política complementa a Política de Reembolso de Despesas (P08) e a Política de Uso de Equipamentos Corporativos (P07).

17.2. Casos não previstos serão avaliados pela área Financeira em conjunto com a liderança responsável.

17.3. A Helm Tech poderá revisar esta política sempre que necessário para adequação operacional, financeira ou regulatória.

17.4. Esta política entra em vigor na data de sua publicação e permanecerá válida até sua revisão ou substituição.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 24.19s |
| Context Recall | 1.0000 | 26.99s |
| Faithfulness | 1.0000 | 64.69s |
| Answer Relevancy | 0.7611 | 77.07s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q078

## Pergunta

Como funciona o reembolso por quilometragem?

## Resposta gerada

Com base no contexto fornecido, o uso de veículo próprio poderá ser autorizado para deslocamentos corporativos e, nesses casos, será aplicado o reembolso de **R$ 1,20 por quilômetro rodado**.

Para isso, o colaborador deverá informar:
* origem;
* destino;
* quilometragem percorrida;
* finalidade da viagem.

## Contexto recuperado

### Contexto 1

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

## **9\. Fluxo de Aprovação**

### **9.1 Etapas**

O processo seguirá as seguintes etapas:

1. registro da despesa pelo colaborador;  
2. validação do gestor responsável;  
3. análise financeira;  
4. aprovação final;  
5. pagamento do reembolso.

### **9.2 Ajustes e Correções**

A área Financeira poderá solicitar informações complementares ou devolução da solicitação para correção.

## **10\. Pagamento**

### **10.1 Prazo**

O pagamento do reembolso será realizado em até:

**10 dias úteis após aprovação final da solicitação.**

### **10.2 Forma de Pagamento**

Os valores serão creditados juntamente com a folha de pagamento ou por meio do processo financeiro definido pela empresa.

## **11\. Auditoria e Conformidade**

A Helm Tech poderá realizar auditorias periódicas para verificar:

* conformidade das despesas;  
* autenticidade dos comprovantes;  
* aderência aos limites estabelecidos;  
* utilização adequada dos recursos corporativos.

Solicitações poderão ser revisadas mesmo após aprovação.

# **P08 – Política de Reembolso de Despesas**

## **1\. Objetivo**

Esta política estabelece as diretrizes para solicitação, aprovação e reembolso de despesas corporativas realizadas por colaboradores da Helm Tech no exercício de suas atividades profissionais.

O objetivo é garantir o uso adequado dos recursos financeiros da empresa, promovendo transparência, rastreabilidade e conformidade na gestão das despesas corporativas.

## **2\. Escopo**

Esta política aplica-se a todos os colaboradores efetivos da Helm Tech autorizados a realizar despesas em nome da empresa.

As diretrizes previstas neste documento abrangem despesas relacionadas a:

* viagens corporativas;  
* reuniões com clientes;  
* eventos profissionais;  
* representação institucional;  
* atividades previamente autorizadas pela liderança.

## **3\. Princípios Gerais**

As despesas corporativas deverão:

* possuir finalidade profissional legítima;  
* estar relacionadas às atividades da empresa;  
* ser registradas no sistema oficial de reembolsos;  
* possuir documentação comprobatória adequada;  
* respeitar os limites estabelecidos nesta política.

Despesas pessoais não serão reembolsadas em nenhuma circunstância.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 19.03s |
| Context Recall | 1.0000 | 26.35s |
| Faithfulness | 1.0000 | 66.77s |
| Answer Relevancy | 0.8184 | 86.13s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q079

## Pergunta

Posso solicitar reembolso de hospedagem?

## Resposta gerada

Sim. As despesas de hospedagem são elegíveis quando vinculadas a viagens corporativas aprovadas. 

Os limites máximos por diária são:
* **Capitais:** R$ 600,00
* **Demais cidades:** R$ 450,00

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional. Além disso, a hospedagem deverá ser compatível com os objetivos da viagem e respeitar os princípios de economicidade.

## Contexto recuperado

### Contexto 1

## **8\. Hospedagem**

### **8.1 Diretrizes Gerais**

A hospedagem deverá ser compatível com os objetivos da viagem e respeitar os princípios de economicidade.

### **8.2 Limites**

Os limites financeiros para hospedagem seguem as disposições previstas na Política de Reembolso de Despesas (P08).

## **9\. Alimentação**

### **9.1 Regras Gerais**

As despesas com alimentação durante viagens corporativas deverão observar os limites estabelecidos na Política de Reembolso de Despesas (P08).

### **9.2 Consumo Responsável**

Os colaboradores deverão adotar práticas compatíveis com os princípios de utilização responsável dos recursos corporativos.

## **10\. Adiantamento de Viagem**

### **10.1 Solicitação**

O colaborador poderá solicitar adiantamento financeiro para cobertura de despesas previstas da viagem.

### **10.2 Limite**

O adiantamento poderá corresponder a até 70% do valor estimado da viagem.

### **10.3 Prazo**

A solicitação deverá ser realizada com antecedência mínima de 5 dias úteis em relação à data de início da viagem.

### **10.4 Prestação de Contas**

Após o retorno, o colaborador deverá apresentar prestação de contas por meio dos processos definidos pela área Financeira.

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

# **P08 – Política de Reembolso de Despesas**

## **1\. Objetivo**

Esta política estabelece as diretrizes para solicitação, aprovação e reembolso de despesas corporativas realizadas por colaboradores da Helm Tech no exercício de suas atividades profissionais.

O objetivo é garantir o uso adequado dos recursos financeiros da empresa, promovendo transparência, rastreabilidade e conformidade na gestão das despesas corporativas.

## **2\. Escopo**

Esta política aplica-se a todos os colaboradores efetivos da Helm Tech autorizados a realizar despesas em nome da empresa.

As diretrizes previstas neste documento abrangem despesas relacionadas a:

* viagens corporativas;  
* reuniões com clientes;  
* eventos profissionais;  
* representação institucional;  
* atividades previamente autorizadas pela liderança.

## **3\. Princípios Gerais**

As despesas corporativas deverão:

* possuir finalidade profissional legítima;  
* estar relacionadas às atividades da empresa;  
* ser registradas no sistema oficial de reembolsos;  
* possuir documentação comprobatória adequada;  
* respeitar os limites estabelecidos nesta política.

Despesas pessoais não serão reembolsadas em nenhuma circunstância.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 19.84s |
| Context Recall | 1.0000 | 27.24s |
| Faithfulness | 0.8750 | 76.86s |
| Answer Relevancy | 0.6543 | 81.27s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q080

## Pergunta

Estou em São Paulo e o hotel custa R$ 750 por diária. Posso solicitar reembolso integral?

## Resposta gerada

Não, você não pode solicitar o reembolso integral nesse valor. 

De acordo com o contexto, São Paulo é considerada uma capital, e o limite máximo para hospedagem em capitais é de **R$ 600,00** por diária. 

Valores superiores a R$ 600,00 deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

## Contexto recuperado

### Contexto 1

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

# **P08 – Política de Reembolso de Despesas**

## **1\. Objetivo**

Esta política estabelece as diretrizes para solicitação, aprovação e reembolso de despesas corporativas realizadas por colaboradores da Helm Tech no exercício de suas atividades profissionais.

O objetivo é garantir o uso adequado dos recursos financeiros da empresa, promovendo transparência, rastreabilidade e conformidade na gestão das despesas corporativas.

## **2\. Escopo**

Esta política aplica-se a todos os colaboradores efetivos da Helm Tech autorizados a realizar despesas em nome da empresa.

As diretrizes previstas neste documento abrangem despesas relacionadas a:

* viagens corporativas;  
* reuniões com clientes;  
* eventos profissionais;  
* representação institucional;  
* atividades previamente autorizadas pela liderança.

## **3\. Princípios Gerais**

As despesas corporativas deverão:

* possuir finalidade profissional legítima;  
* estar relacionadas às atividades da empresa;  
* ser registradas no sistema oficial de reembolsos;  
* possuir documentação comprobatória adequada;  
* respeitar os limites estabelecidos nesta política.

Despesas pessoais não serão reembolsadas em nenhuma circunstância.

## **6\. Despesas Não Elegíveis**

Não serão reembolsadas:

* despesas pessoais;  
* internet residencial;  
* energia elétrica;  
* alimentação cotidiana do colaborador;  
* equipamentos pessoais;  
* assinaturas particulares;  
* multas de trânsito;  
* despesas de familiares;  
* entretenimento pessoal;  
* bebidas alcoólicas;  
* compras sem relação com atividades corporativas.

As despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## **7\. Comprovantes**

### **7.1 Documentos Aceitos**

Serão aceitos:

* nota fiscal;  
* cupom fiscal contendo identificação do estabelecimento;  
* recibos oficiais;  
* comprovantes emitidos por fornecedores formalmente identificados.

### **7.2 Documentos Não Aceitos**

Não serão aceitos:

* comprovantes ilegíveis;  
* imagens incompletas;  
* comprovantes sem identificação do fornecedor;  
* comprovantes de cartão de crédito sem detalhamento da despesa;  
* documentos alterados ou adulterados.

### **7.3 Conservação**

Os comprovantes deverão ser mantidos pelo colaborador até a conclusão do processo de aprovação.

## **8\. Prazo para Solicitação**

### **8.1 Registro da Despesa**

As despesas deverão ser registradas no HEM em até:

**30 dias corridos após sua realização.**

### **8.2 Solicitações Fora do Prazo**

Solicitações fora do prazo poderão ser recusadas pela área Financeira, salvo situações excepcionais devidamente justificadas.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 24.84s |
| Context Recall | 1.0000 | 34.08s |
| Faithfulness | 0.3333 | 66.95s |
| Answer Relevancy | 0.6893 | 88.65s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q081

## Pergunta

Qual o limite de hospedagem em cidades que não são capitais?

## Resposta gerada

O limite por diária para hospedagem em demais cidades é de **R$ 450,00**.

## Contexto recuperado

### Contexto 1

## **8\. Hospedagem**

### **8.1 Diretrizes Gerais**

A hospedagem deverá ser compatível com os objetivos da viagem e respeitar os princípios de economicidade.

### **8.2 Limites**

Os limites financeiros para hospedagem seguem as disposições previstas na Política de Reembolso de Despesas (P08).

## **9\. Alimentação**

### **9.1 Regras Gerais**

As despesas com alimentação durante viagens corporativas deverão observar os limites estabelecidos na Política de Reembolso de Despesas (P08).

### **9.2 Consumo Responsável**

Os colaboradores deverão adotar práticas compatíveis com os princípios de utilização responsável dos recursos corporativos.

## **10\. Adiantamento de Viagem**

### **10.1 Solicitação**

O colaborador poderá solicitar adiantamento financeiro para cobertura de despesas previstas da viagem.

### **10.2 Limite**

O adiantamento poderá corresponder a até 70% do valor estimado da viagem.

### **10.3 Prazo**

A solicitação deverá ser realizada com antecedência mínima de 5 dias úteis em relação à data de início da viagem.

### **10.4 Prestação de Contas**

Após o retorno, o colaborador deverá apresentar prestação de contas por meio dos processos definidos pela área Financeira.

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

## **5\. Aprovação**

### **5.1 Viagens Nacionais**

As viagens nacionais deverão ser aprovadas pelo gestor imediato do colaborador.

### **5.2 Viagens Internacionais**

As viagens internacionais exigem aprovação de:

* gestor imediato;  
* diretor da área responsável.

### **5.3 Alterações**

Mudanças significativas no escopo, duração ou custo da viagem deverão ser submetidas a nova aprovação.

## **6\. Reservas e Contratações**

### **6.1 Processo Oficial**

As reservas de passagens, hospedagens e demais serviços deverão ser realizadas pelos canais corporativos definidos pela empresa.

### **6.2 Contratações Diretas**

Reservas realizadas diretamente pelo colaborador sem autorização prévia poderão não ser reembolsadas.

### **6.3 Otimização de Custos**

Sempre que possível deverão ser priorizadas alternativas que conciliem qualidade, segurança e eficiência financeira.

## **7\. Transporte**

### **7.1 Transporte Aéreo**

As viagens aéreas deverão ser realizadas em classe econômica.

### **7.2 Classe Executiva**

A utilização de classe executiva poderá ser autorizada para:

* voos com duração superior a 8 horas;  
* situações aprovadas previamente pela diretoria.

### **7.3 Transporte Terrestre**

São permitidos:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* locação de veículos previamente aprovada.

### **7.4 Veículo Próprio**

A utilização de veículo próprio deverá seguir as regras previstas na Política de Reembolso de Despesas (P08).

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 21.87s |
| Context Recall | 1.0000 | 26.37s |
| Faithfulness | 1.0000 | 53.61s |
| Answer Relevancy | 0.8443 | 68.54s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q082

## Pergunta

Posso solicitar reembolso de alimentação durante viagens?

## Resposta gerada

Sim. Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação, respeitando o limite diário de R$ 150,00 por dia.

## Contexto recuperado

### Contexto 1

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

## **8\. Hospedagem**

### **8.1 Diretrizes Gerais**

A hospedagem deverá ser compatível com os objetivos da viagem e respeitar os princípios de economicidade.

### **8.2 Limites**

Os limites financeiros para hospedagem seguem as disposições previstas na Política de Reembolso de Despesas (P08).

## **9\. Alimentação**

### **9.1 Regras Gerais**

As despesas com alimentação durante viagens corporativas deverão observar os limites estabelecidos na Política de Reembolso de Despesas (P08).

### **9.2 Consumo Responsável**

Os colaboradores deverão adotar práticas compatíveis com os princípios de utilização responsável dos recursos corporativos.

## **10\. Adiantamento de Viagem**

### **10.1 Solicitação**

O colaborador poderá solicitar adiantamento financeiro para cobertura de despesas previstas da viagem.

### **10.2 Limite**

O adiantamento poderá corresponder a até 70% do valor estimado da viagem.

### **10.3 Prazo**

A solicitação deverá ser realizada com antecedência mínima de 5 dias úteis em relação à data de início da viagem.

### **10.4 Prestação de Contas**

Após o retorno, o colaborador deverá apresentar prestação de contas por meio dos processos definidos pela área Financeira.

# **P08 – Política de Reembolso de Despesas**

## **1\. Objetivo**

Esta política estabelece as diretrizes para solicitação, aprovação e reembolso de despesas corporativas realizadas por colaboradores da Helm Tech no exercício de suas atividades profissionais.

O objetivo é garantir o uso adequado dos recursos financeiros da empresa, promovendo transparência, rastreabilidade e conformidade na gestão das despesas corporativas.

## **2\. Escopo**

Esta política aplica-se a todos os colaboradores efetivos da Helm Tech autorizados a realizar despesas em nome da empresa.

As diretrizes previstas neste documento abrangem despesas relacionadas a:

* viagens corporativas;  
* reuniões com clientes;  
* eventos profissionais;  
* representação institucional;  
* atividades previamente autorizadas pela liderança.

## **3\. Princípios Gerais**

As despesas corporativas deverão:

* possuir finalidade profissional legítima;  
* estar relacionadas às atividades da empresa;  
* ser registradas no sistema oficial de reembolsos;  
* possuir documentação comprobatória adequada;  
* respeitar os limites estabelecidos nesta política.

Despesas pessoais não serão reembolsadas em nenhuma circunstância.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 24.20s |
| Context Recall | 1.0000 | 30.07s |
| Faithfulness | 1.0000 | 66.04s |
| Answer Relevancy | 0.8326 | 75.54s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q083

## Pergunta

Durante uma viagem corporativa gastei R$ 180 em alimentação. Posso solicitar reembolso integral?

## Resposta gerada

Não, você não pode solicitar o reembolso integral de R$ 180,00. 

De acordo com o contexto, o limite diário para reembolso de despesas com alimentação em viagens corporativas é de **R$ 150,00 por dia**.

## Contexto recuperado

### Contexto 1

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

## **8\. Hospedagem**

### **8.1 Diretrizes Gerais**

A hospedagem deverá ser compatível com os objetivos da viagem e respeitar os princípios de economicidade.

### **8.2 Limites**

Os limites financeiros para hospedagem seguem as disposições previstas na Política de Reembolso de Despesas (P08).

## **9\. Alimentação**

### **9.1 Regras Gerais**

As despesas com alimentação durante viagens corporativas deverão observar os limites estabelecidos na Política de Reembolso de Despesas (P08).

### **9.2 Consumo Responsável**

Os colaboradores deverão adotar práticas compatíveis com os princípios de utilização responsável dos recursos corporativos.

## **10\. Adiantamento de Viagem**

### **10.1 Solicitação**

O colaborador poderá solicitar adiantamento financeiro para cobertura de despesas previstas da viagem.

### **10.2 Limite**

O adiantamento poderá corresponder a até 70% do valor estimado da viagem.

### **10.3 Prazo**

A solicitação deverá ser realizada com antecedência mínima de 5 dias úteis em relação à data de início da viagem.

### **10.4 Prestação de Contas**

Após o retorno, o colaborador deverá apresentar prestação de contas por meio dos processos definidos pela área Financeira.

## **6\. Despesas Não Elegíveis**

Não serão reembolsadas:

* despesas pessoais;  
* internet residencial;  
* energia elétrica;  
* alimentação cotidiana do colaborador;  
* equipamentos pessoais;  
* assinaturas particulares;  
* multas de trânsito;  
* despesas de familiares;  
* entretenimento pessoal;  
* bebidas alcoólicas;  
* compras sem relação com atividades corporativas.

As despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## **7\. Comprovantes**

### **7.1 Documentos Aceitos**

Serão aceitos:

* nota fiscal;  
* cupom fiscal contendo identificação do estabelecimento;  
* recibos oficiais;  
* comprovantes emitidos por fornecedores formalmente identificados.

### **7.2 Documentos Não Aceitos**

Não serão aceitos:

* comprovantes ilegíveis;  
* imagens incompletas;  
* comprovantes sem identificação do fornecedor;  
* comprovantes de cartão de crédito sem detalhamento da despesa;  
* documentos alterados ou adulterados.

### **7.3 Conservação**

Os comprovantes deverão ser mantidos pelo colaborador até a conclusão do processo de aprovação.

## **8\. Prazo para Solicitação**

### **8.1 Registro da Despesa**

As despesas deverão ser registradas no HEM em até:

**30 dias corridos após sua realização.**

### **8.2 Solicitações Fora do Prazo**

Solicitações fora do prazo poderão ser recusadas pela área Financeira, salvo situações excepcionais devidamente justificadas.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 27.18s |
| Context Recall | 1.0000 | 29.67s |
| Faithfulness | 1.0000 | 57.55s |
| Answer Relevancy | 0.8224 | 76.71s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q084

## Pergunta

Posso solicitar reembolso da minha internet residencial?

## Resposta gerada

Não. De acordo com o contexto, a internet residencial é considerada uma despesa não elegível e não será reembolsada. Além disso, as despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## Contexto recuperado

### Contexto 1

## **6\. Despesas Não Elegíveis**

Não serão reembolsadas:

* despesas pessoais;  
* internet residencial;  
* energia elétrica;  
* alimentação cotidiana do colaborador;  
* equipamentos pessoais;  
* assinaturas particulares;  
* multas de trânsito;  
* despesas de familiares;  
* entretenimento pessoal;  
* bebidas alcoólicas;  
* compras sem relação com atividades corporativas.

As despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## **7\. Comprovantes**

### **7.1 Documentos Aceitos**

Serão aceitos:

* nota fiscal;  
* cupom fiscal contendo identificação do estabelecimento;  
* recibos oficiais;  
* comprovantes emitidos por fornecedores formalmente identificados.

### **7.2 Documentos Não Aceitos**

Não serão aceitos:

* comprovantes ilegíveis;  
* imagens incompletas;  
* comprovantes sem identificação do fornecedor;  
* comprovantes de cartão de crédito sem detalhamento da despesa;  
* documentos alterados ou adulterados.

### **7.3 Conservação**

Os comprovantes deverão ser mantidos pelo colaborador até a conclusão do processo de aprovação.

## **8\. Prazo para Solicitação**

### **8.1 Registro da Despesa**

As despesas deverão ser registradas no HEM em até:

**30 dias corridos após sua realização.**

### **8.2 Solicitações Fora do Prazo**

Solicitações fora do prazo poderão ser recusadas pela área Financeira, salvo situações excepcionais devidamente justificadas.

## **6\. Modalidades Não Elegíveis**

Não serão elegíveis:

* cursos recreativos;  
* atividades de lazer;  
* formações sem relação com o desenvolvimento profissional;  
* cursos preparatórios para concursos públicos;  
* treinamentos sem comprovação de instituição responsável;  
* cursos cuja finalidade não esteja alinhada às atividades profissionais do colaborador.

## **7\. Limites Financeiros**

O limite anual de reembolso será de R$ 5.000,00 por colaborador.

O limite considera todas as modalidades contempladas por esta política.

Valores que excedam o limite estabelecido serão de responsabilidade exclusiva do colaborador.

## **8\. Percentuais de Reembolso**

| Modalidade | Percentual de Reembolso |
| :---- | :---- |
| Graduação | 50% |
| Pós-Graduação | 70% |
| MBA | 70% |
| Certificações | 100% da primeira tentativa aprovada previamente |

Os percentuais incidem exclusivamente sobre despesas elegíveis previamente aprovadas.

## **9\. Certificações Profissionais**

### **9.1 Aprovação Prévia**

Toda certificação deverá ser aprovada antes da realização da inscrição.

Inscrições realizadas sem autorização prévia não serão reembolsadas.

### **9.2 Primeira Tentativa**

A Helm Tech custeará integralmente a primeira tentativa de certificações aprovadas.

### **9.3 Reprovação**

Em caso de reprovação, eventuais novas tentativas serão custeadas pelo próprio colaborador.

### **9.4 Compartilhamento de Conhecimento**

A empresa poderá solicitar que colaboradores certificados compartilhem conhecimentos adquiridos por meio de apresentações internas, workshops ou treinamentos para suas equipes.

## **10\. Solicitação e Reembolso**

O processo de solicitação deverá seguir as etapas abaixo:

1. envio da solicitação pelo portal interno;  
2. análise da liderança imediata;  
3. aprovação do Recursos Humanos;  
4. apresentação de documentação comprobatória;  
5. processamento do reembolso pela área financeira.

Poderão ser exigidos:

* comprovantes de matrícula;  
* comprovantes de pagamento;  
* certificados de conclusão;  
* resultados de certificações;  
* documentos adicionais quando necessários.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 32.62s |
| Context Recall | 0.5000 | 25.02s |
| Faithfulness | 1.0000 | 58.17s |
| Answer Relevancy | 0.8338 | 73.43s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q085

## Pergunta

Quais comprovantes são aceitos para reembolso?

## Resposta gerada

Com base no contexto fornecido, os seguintes documentos são aceitos como comprovantes:

* nota fiscal;
* cupom fiscal contendo identificação do estabelecimento;
* recibos oficiais;
* comprovantes emitidos por fornecedores formalmente identificados.

## Contexto recuperado

### Contexto 1

## **6\. Despesas Não Elegíveis**

Não serão reembolsadas:

* despesas pessoais;  
* internet residencial;  
* energia elétrica;  
* alimentação cotidiana do colaborador;  
* equipamentos pessoais;  
* assinaturas particulares;  
* multas de trânsito;  
* despesas de familiares;  
* entretenimento pessoal;  
* bebidas alcoólicas;  
* compras sem relação com atividades corporativas.

As despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## **7\. Comprovantes**

### **7.1 Documentos Aceitos**

Serão aceitos:

* nota fiscal;  
* cupom fiscal contendo identificação do estabelecimento;  
* recibos oficiais;  
* comprovantes emitidos por fornecedores formalmente identificados.

### **7.2 Documentos Não Aceitos**

Não serão aceitos:

* comprovantes ilegíveis;  
* imagens incompletas;  
* comprovantes sem identificação do fornecedor;  
* comprovantes de cartão de crédito sem detalhamento da despesa;  
* documentos alterados ou adulterados.

### **7.3 Conservação**

Os comprovantes deverão ser mantidos pelo colaborador até a conclusão do processo de aprovação.

## **8\. Prazo para Solicitação**

### **8.1 Registro da Despesa**

As despesas deverão ser registradas no HEM em até:

**30 dias corridos após sua realização.**

### **8.2 Solicitações Fora do Prazo**

Solicitações fora do prazo poderão ser recusadas pela área Financeira, salvo situações excepcionais devidamente justificadas.

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

## **4\. Sistema de Gestão de Despesas**

### **4.1 Sistema Oficial**

Todas as solicitações de reembolso deverão ser registradas no sistema Helm Expense Manager (HEM).

### **4.2 Registro Obrigatório**

O colaborador deverá registrar:

* data da despesa;  
* categoria;  
* valor;  
* justificativa;  
* centro de custo aplicável;  
* comprovantes exigidos.

Solicitações realizadas por outros canais poderão ser recusadas.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 28.12s |
| Context Recall | 1.0000 | 26.21s |
| Faithfulness | 1.0000 | 56.23s |
| Answer Relevancy | 0.8344 | 70.34s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q086

## Pergunta

Em quanto tempo receberei meu reembolso?

## Resposta gerada

O pagamento do reembolso será realizado em até 10 dias úteis após a aprovação final da solicitação.

## Contexto recuperado

### Contexto 1

## **9\. Fluxo de Aprovação**

### **9.1 Etapas**

O processo seguirá as seguintes etapas:

1. registro da despesa pelo colaborador;  
2. validação do gestor responsável;  
3. análise financeira;  
4. aprovação final;  
5. pagamento do reembolso.

### **9.2 Ajustes e Correções**

A área Financeira poderá solicitar informações complementares ou devolução da solicitação para correção.

## **10\. Pagamento**

### **10.1 Prazo**

O pagamento do reembolso será realizado em até:

**10 dias úteis após aprovação final da solicitação.**

### **10.2 Forma de Pagamento**

Os valores serão creditados juntamente com a folha de pagamento ou por meio do processo financeiro definido pela empresa.

## **11\. Auditoria e Conformidade**

A Helm Tech poderá realizar auditorias periódicas para verificar:

* conformidade das despesas;  
* autenticidade dos comprovantes;  
* aderência aos limites estabelecidos;  
* utilização adequada dos recursos corporativos.

Solicitações poderão ser revisadas mesmo após aprovação.

## **6\. Despesas Não Elegíveis**

Não serão reembolsadas:

* despesas pessoais;  
* internet residencial;  
* energia elétrica;  
* alimentação cotidiana do colaborador;  
* equipamentos pessoais;  
* assinaturas particulares;  
* multas de trânsito;  
* despesas de familiares;  
* entretenimento pessoal;  
* bebidas alcoólicas;  
* compras sem relação com atividades corporativas.

As despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## **7\. Comprovantes**

### **7.1 Documentos Aceitos**

Serão aceitos:

* nota fiscal;  
* cupom fiscal contendo identificação do estabelecimento;  
* recibos oficiais;  
* comprovantes emitidos por fornecedores formalmente identificados.

### **7.2 Documentos Não Aceitos**

Não serão aceitos:

* comprovantes ilegíveis;  
* imagens incompletas;  
* comprovantes sem identificação do fornecedor;  
* comprovantes de cartão de crédito sem detalhamento da despesa;  
* documentos alterados ou adulterados.

### **7.3 Conservação**

Os comprovantes deverão ser mantidos pelo colaborador até a conclusão do processo de aprovação.

## **8\. Prazo para Solicitação**

### **8.1 Registro da Despesa**

As despesas deverão ser registradas no HEM em até:

**30 dias corridos após sua realização.**

### **8.2 Solicitações Fora do Prazo**

Solicitações fora do prazo poderão ser recusadas pela área Financeira, salvo situações excepcionais devidamente justificadas.

## **7\. Implementação**

Após aprovação, a equipe responsável executará a configuração solicitada.

As atividades poderão incluir:

* criação de usuários;  
* inclusão em grupos;  
* atribuição de permissões;  
* ativação de MFA;  
* criação de contas administrativas.

Após conclusão, o chamado será atualizado no sistema.

## **8\. Níveis de Serviço (SLA)**

Os prazos abaixo consideram solicitações completas e devidamente aprovadas.

| Tipo de Solicitação | Prazo Máximo |
| :---- | :---- |
| Reset de Senha | 4 horas úteis |
| Desbloqueio de Conta | 4 horas úteis |
| Novo Acesso | 2 dias úteis |
| Alteração de Perfil | 2 dias úteis |
| Remoção de Acesso | 1 dia útil |
| Acesso Temporário | 2 dias úteis |
| Acesso Privilegiado | 5 dias úteis |

Demandas de alta complexidade poderão exigir prazo adicional.

## **9\. Acompanhamento**

O solicitante poderá acompanhar o chamado diretamente pelo Helm Service Desk.

Serão disponibilizadas informações como:

* número do chamado;  
* responsável atual;  
* status;  
* aprovações pendentes;  
* histórico de atividades;  
* comentários registrados.

## **10\. Cancelamento**

Chamados poderão ser cancelados:

* pelo solicitante;  
* pelo gestor responsável;  
* pela equipe de Tecnologia da Informação.

O cancelamento poderá ocorrer quando:

* a demanda deixar de ser necessária;  
* forem identificadas informações inconsistentes;  
* não houver retorno do solicitante após solicitação de esclarecimentos.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 22.03s |
| Context Recall | 1.0000 | 21.10s |
| Faithfulness | 1.0000 | 55.18s |
| Answer Relevancy | 0.8922 | 70.00s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q087

## Pergunta

Tenho uma viagem aprovada para a próxima semana. Posso solicitar um adiantamento para cobrir as despesas previstas?

## Resposta gerada

Sim, o colaborador poderá solicitar adiantamento financeiro para cobertura de despesas previstas da viagem. O adiantamento poderá corresponder a até 70% do valor estimado da viagem, e a solicitação deve ser realizada com antecedência mínima de 5 dias úteis em relação à data de início da viagem.

## Contexto recuperado

### Contexto 1

## **8\. Hospedagem**

### **8.1 Diretrizes Gerais**

A hospedagem deverá ser compatível com os objetivos da viagem e respeitar os princípios de economicidade.

### **8.2 Limites**

Os limites financeiros para hospedagem seguem as disposições previstas na Política de Reembolso de Despesas (P08).

## **9\. Alimentação**

### **9.1 Regras Gerais**

As despesas com alimentação durante viagens corporativas deverão observar os limites estabelecidos na Política de Reembolso de Despesas (P08).

### **9.2 Consumo Responsável**

Os colaboradores deverão adotar práticas compatíveis com os princípios de utilização responsável dos recursos corporativos.

## **10\. Adiantamento de Viagem**

### **10.1 Solicitação**

O colaborador poderá solicitar adiantamento financeiro para cobertura de despesas previstas da viagem.

### **10.2 Limite**

O adiantamento poderá corresponder a até 70% do valor estimado da viagem.

### **10.3 Prazo**

A solicitação deverá ser realizada com antecedência mínima de 5 dias úteis em relação à data de início da viagem.

### **10.4 Prestação de Contas**

Após o retorno, o colaborador deverá apresentar prestação de contas por meio dos processos definidos pela área Financeira.

## **15\. Prestação de Contas**

### **15.1 Registro de Despesas**

Todas as despesas elegíveis deverão ser registradas no Helm Expense Manager (HEM).

### **15.2 Comprovantes**

O colaborador deverá anexar os comprovantes exigidos pela Política de Reembolso de Despesas (P08).

### **15.3 Regularização**

Diferenças entre valores adiantados e despesas efetivamente realizadas deverão ser regularizadas conforme orientação da área Financeira.

## **16\. Responsabilidades**

### **Do Colaborador**

* planejar adequadamente a viagem;  
* utilizar recursos corporativos de forma responsável;  
* manter documentação válida;  
* registrar despesas corretamente;  
* prestar contas nos prazos estabelecidos.

### **Do Gestor**

* avaliar a necessidade da viagem;  
* aprovar deslocamentos compatíveis com os objetivos da área;  
* acompanhar resultados obtidos.

### **Da Área Financeira**

* processar adiantamentos;  
* validar prestações de contas;  
* analisar despesas registradas.

## **17\. Disposições Finais**

17.1. Esta política complementa a Política de Reembolso de Despesas (P08) e a Política de Uso de Equipamentos Corporativos (P07).

17.2. Casos não previstos serão avaliados pela área Financeira em conjunto com a liderança responsável.

17.3. A Helm Tech poderá revisar esta política sempre que necessário para adequação operacional, financeira ou regulatória.

17.4. Esta política entra em vigor na data de sua publicação e permanecerá válida até sua revisão ou substituição.

## **5\. Aprovação**

### **5.1 Viagens Nacionais**

As viagens nacionais deverão ser aprovadas pelo gestor imediato do colaborador.

### **5.2 Viagens Internacionais**

As viagens internacionais exigem aprovação de:

* gestor imediato;  
* diretor da área responsável.

### **5.3 Alterações**

Mudanças significativas no escopo, duração ou custo da viagem deverão ser submetidas a nova aprovação.

## **6\. Reservas e Contratações**

### **6.1 Processo Oficial**

As reservas de passagens, hospedagens e demais serviços deverão ser realizadas pelos canais corporativos definidos pela empresa.

### **6.2 Contratações Diretas**

Reservas realizadas diretamente pelo colaborador sem autorização prévia poderão não ser reembolsadas.

### **6.3 Otimização de Custos**

Sempre que possível deverão ser priorizadas alternativas que conciliem qualidade, segurança e eficiência financeira.

## **7\. Transporte**

### **7.1 Transporte Aéreo**

As viagens aéreas deverão ser realizadas em classe econômica.

### **7.2 Classe Executiva**

A utilização de classe executiva poderá ser autorizada para:

* voos com duração superior a 8 horas;  
* situações aprovadas previamente pela diretoria.

### **7.3 Transporte Terrestre**

São permitidos:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* locação de veículos previamente aprovada.

### **7.4 Veículo Próprio**

A utilização de veículo próprio deverá seguir as regras previstas na Política de Reembolso de Despesas (P08).

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 26.90s |
| Context Recall | 1.0000 | 27.24s |
| Faithfulness | 1.0000 | 55.15s |
| Answer Relevancy | 0.8094 | 81.21s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q088

## Pergunta

Vou realizar uma viagem internacional a trabalho. Preciso contratar seguro viagem?

## Resposta gerada

Não, o custo e a responsabilidade pelo seguro viagem não ficam a cargo da contratação direta pelo colaborador. Conforme o contexto, toda viagem internacional deverá possuir seguro viagem válido durante todo o período da deslocação, e o custo do seguro será assumido pela empresa.

## Contexto recuperado

### Contexto 1

## **11\. Viagens Internacionais**

### **11.1 Seguro Viagem**

Toda viagem internacional deverá possuir seguro viagem válido durante todo o período da deslocação.

O custo do seguro será assumido pela empresa.

### **11.2 Documentação**

É responsabilidade do colaborador garantir a regularidade dos documentos necessários para a viagem.

Incluem-se:

* passaporte;  
* vistos;  
* autorizações migratórias;  
* certificados exigidos pelo país de destino.

### **11.3 Legislação Local**

O colaborador deverá respeitar a legislação vigente no país visitado.

## **12\. Equipamentos Corporativos**

### **12.1 Utilização**

A utilização de equipamentos corporativos durante viagens deverá seguir a Política de Uso de Equipamentos Corporativos (P07).

### **12.2 Proteção**

Os equipamentos deverão permanecer sob responsabilidade direta do colaborador durante toda a viagem.

## **13\. Alterações e Cancelamentos**

### **13.1 Comunicação**

Alterações ou cancelamentos deverão ser comunicados imediatamente ao gestor responsável.

### **13.2 Custos**

Custos decorrentes de alterações ou cancelamentos sem justificativa poderão ser analisados individualmente.

## **14\. Situações de Emergência**

Durante a viagem, o colaborador deverá comunicar imediatamente situações que possam impactar:

* sua segurança;  
* a continuidade das atividades;  
* os recursos corporativos;  
* os compromissos profissionais agendados.

## **10\. Trabalho Remoto e Internacional**

### **10.1 Trabalho Remoto**

Os equipamentos corporativos poderão ser utilizados em regime remoto, observadas as diretrizes previstas nas políticas da empresa.

### **10.2 Trabalho Internacional**

A utilização dos equipamentos corporativos fora do território nacional dependerá de aprovação prévia do gestor responsável e da área de Tecnologia da Informação.

### **10.3 Segurança**

Durante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos.

## **11\. Perda, Roubo e Furto**

### **11.1 Comunicação Imediata**

Situações de perda, roubo ou furto deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk.

### **11.2 Boletim de Ocorrência**

Nos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente.

### **11.3 Bloqueio de Acessos**

A empresa poderá bloquear acessos corporativos e adotar medidas de proteção dos dados armazenados no equipamento.

## **5\. Aprovação**

### **5.1 Viagens Nacionais**

As viagens nacionais deverão ser aprovadas pelo gestor imediato do colaborador.

### **5.2 Viagens Internacionais**

As viagens internacionais exigem aprovação de:

* gestor imediato;  
* diretor da área responsável.

### **5.3 Alterações**

Mudanças significativas no escopo, duração ou custo da viagem deverão ser submetidas a nova aprovação.

## **6\. Reservas e Contratações**

### **6.1 Processo Oficial**

As reservas de passagens, hospedagens e demais serviços deverão ser realizadas pelos canais corporativos definidos pela empresa.

### **6.2 Contratações Diretas**

Reservas realizadas diretamente pelo colaborador sem autorização prévia poderão não ser reembolsadas.

### **6.3 Otimização de Custos**

Sempre que possível deverão ser priorizadas alternativas que conciliem qualidade, segurança e eficiência financeira.

## **7\. Transporte**

### **7.1 Transporte Aéreo**

As viagens aéreas deverão ser realizadas em classe econômica.

### **7.2 Classe Executiva**

A utilização de classe executiva poderá ser autorizada para:

* voos com duração superior a 8 horas;  
* situações aprovadas previamente pela diretoria.

### **7.3 Transporte Terrestre**

São permitidos:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* locação de veículos previamente aprovada.

### **7.4 Veículo Próprio**

A utilização de veículo próprio deverá seguir as regras previstas na Política de Reembolso de Despesas (P08).

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 23.00s |
| Context Recall | 1.0000 | 27.10s |
| Faithfulness | 0.5000 | 65.53s |
| Answer Relevancy | 0.8086 | 79.22s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q089

## Pergunta

Durante uma viagem corporativa para São Paulo, encontrei um hotel acima do limite de R$ 600. Posso ultrapassar esse limite e ainda ter a despesa reembolsada?

## Resposta gerada

Valores superiores aos limites de hospedagem (R$ 600,00 para capitais e R$ 450,00 para demais cidades) deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

## Contexto recuperado

### Contexto 1

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

## **8\. Hospedagem**

### **8.1 Diretrizes Gerais**

A hospedagem deverá ser compatível com os objetivos da viagem e respeitar os princípios de economicidade.

### **8.2 Limites**

Os limites financeiros para hospedagem seguem as disposições previstas na Política de Reembolso de Despesas (P08).

## **9\. Alimentação**

### **9.1 Regras Gerais**

As despesas com alimentação durante viagens corporativas deverão observar os limites estabelecidos na Política de Reembolso de Despesas (P08).

### **9.2 Consumo Responsável**

Os colaboradores deverão adotar práticas compatíveis com os princípios de utilização responsável dos recursos corporativos.

## **10\. Adiantamento de Viagem**

### **10.1 Solicitação**

O colaborador poderá solicitar adiantamento financeiro para cobertura de despesas previstas da viagem.

### **10.2 Limite**

O adiantamento poderá corresponder a até 70% do valor estimado da viagem.

### **10.3 Prazo**

A solicitação deverá ser realizada com antecedência mínima de 5 dias úteis em relação à data de início da viagem.

### **10.4 Prestação de Contas**

Após o retorno, o colaborador deverá apresentar prestação de contas por meio dos processos definidos pela área Financeira.

## **6\. Despesas Não Elegíveis**

Não serão reembolsadas:

* despesas pessoais;  
* internet residencial;  
* energia elétrica;  
* alimentação cotidiana do colaborador;  
* equipamentos pessoais;  
* assinaturas particulares;  
* multas de trânsito;  
* despesas de familiares;  
* entretenimento pessoal;  
* bebidas alcoólicas;  
* compras sem relação com atividades corporativas.

As despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## **7\. Comprovantes**

### **7.1 Documentos Aceitos**

Serão aceitos:

* nota fiscal;  
* cupom fiscal contendo identificação do estabelecimento;  
* recibos oficiais;  
* comprovantes emitidos por fornecedores formalmente identificados.

### **7.2 Documentos Não Aceitos**

Não serão aceitos:

* comprovantes ilegíveis;  
* imagens incompletas;  
* comprovantes sem identificação do fornecedor;  
* comprovantes de cartão de crédito sem detalhamento da despesa;  
* documentos alterados ou adulterados.

### **7.3 Conservação**

Os comprovantes deverão ser mantidos pelo colaborador até a conclusão do processo de aprovação.

## **8\. Prazo para Solicitação**

### **8.1 Registro da Despesa**

As despesas deverão ser registradas no HEM em até:

**30 dias corridos após sua realização.**

### **8.2 Solicitações Fora do Prazo**

Solicitações fora do prazo poderão ser recusadas pela área Financeira, salvo situações excepcionais devidamente justificadas.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 23.08s |
| Context Recall | 1.0000 | 24.65s |
| Faithfulness | 0.7500 | 69.13s |
| Answer Relevancy | 0.8279 | 77.51s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q090

## Pergunta

Realizei uma despesa corporativa há 25 dias, tenho a nota fiscal e o comprovante está legível. Posso registrar a despesa no HEM e solicitar reembolso? Quais informações preciso apresentar?

## Resposta gerada

Sim, você pode registrar a despesa no HEM e solicitar o reembolso, pois o prazo para registro é de até 30 dias corridos após a realização da despesa, e a nota fiscal com comprovante legível é um documento aceito.

As informações que você precisa apresentar no sistema Helm Expense Manager (HEM) são:
* data da despesa;
* categoria;
* valor;
* justificativa;
* centro de custo aplicável;
* comprovantes exigidos (nota fiscal).

## Contexto recuperado

### Contexto 1

## **6\. Despesas Não Elegíveis**

Não serão reembolsadas:

* despesas pessoais;  
* internet residencial;  
* energia elétrica;  
* alimentação cotidiana do colaborador;  
* equipamentos pessoais;  
* assinaturas particulares;  
* multas de trânsito;  
* despesas de familiares;  
* entretenimento pessoal;  
* bebidas alcoólicas;  
* compras sem relação com atividades corporativas.

As despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## **7\. Comprovantes**

### **7.1 Documentos Aceitos**

Serão aceitos:

* nota fiscal;  
* cupom fiscal contendo identificação do estabelecimento;  
* recibos oficiais;  
* comprovantes emitidos por fornecedores formalmente identificados.

### **7.2 Documentos Não Aceitos**

Não serão aceitos:

* comprovantes ilegíveis;  
* imagens incompletas;  
* comprovantes sem identificação do fornecedor;  
* comprovantes de cartão de crédito sem detalhamento da despesa;  
* documentos alterados ou adulterados.

### **7.3 Conservação**

Os comprovantes deverão ser mantidos pelo colaborador até a conclusão do processo de aprovação.

## **8\. Prazo para Solicitação**

### **8.1 Registro da Despesa**

As despesas deverão ser registradas no HEM em até:

**30 dias corridos após sua realização.**

### **8.2 Solicitações Fora do Prazo**

Solicitações fora do prazo poderão ser recusadas pela área Financeira, salvo situações excepcionais devidamente justificadas.

## **4\. Sistema de Gestão de Despesas**

### **4.1 Sistema Oficial**

Todas as solicitações de reembolso deverão ser registradas no sistema Helm Expense Manager (HEM).

### **4.2 Registro Obrigatório**

O colaborador deverá registrar:

* data da despesa;  
* categoria;  
* valor;  
* justificativa;  
* centro de custo aplicável;  
* comprovantes exigidos.

Solicitações realizadas por outros canais poderão ser recusadas.

# **P08 – Política de Reembolso de Despesas**

## **1\. Objetivo**

Esta política estabelece as diretrizes para solicitação, aprovação e reembolso de despesas corporativas realizadas por colaboradores da Helm Tech no exercício de suas atividades profissionais.

O objetivo é garantir o uso adequado dos recursos financeiros da empresa, promovendo transparência, rastreabilidade e conformidade na gestão das despesas corporativas.

## **2\. Escopo**

Esta política aplica-se a todos os colaboradores efetivos da Helm Tech autorizados a realizar despesas em nome da empresa.

As diretrizes previstas neste documento abrangem despesas relacionadas a:

* viagens corporativas;  
* reuniões com clientes;  
* eventos profissionais;  
* representação institucional;  
* atividades previamente autorizadas pela liderança.

## **3\. Princípios Gerais**

As despesas corporativas deverão:

* possuir finalidade profissional legítima;  
* estar relacionadas às atividades da empresa;  
* ser registradas no sistema oficial de reembolsos;  
* possuir documentação comprobatória adequada;  
* respeitar os limites estabelecidos nesta política.

Despesas pessoais não serão reembolsadas em nenhuma circunstância.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 21.98s |
| Context Recall | 1.0000 | 34.84s |
| Faithfulness | 1.0000 | 73.25s |
| Answer Relevancy | 0.8388 | 76.87s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q091

## Pergunta

Preciso viajar para São Paulo para uma reunião corporativa autorizada. Quais regras devo observar para que a viagem seja aprovada e para solicitar o reembolso das despesas?

## Resposta gerada

Com base no contexto fornecido da Helm Tech, para que sua viagem e o reembolso das despesas sejam aprovados e realizados, você deve observar as seguintes regras:

**1. Planejamento e Aprovação da Viagem:**
* **Antecedência:** As solicitações de viagem deverão ser realizadas com antecedência mínima de 10 dias úteis (situações emergenciais poderão ser avaliadas excepcionalmente pela liderança responsável).
* **Justificativa obrigatória:** Toda solicitação deverá conter:
  * Objetivo da viagem;
  * Local de destino;
  * Período previsto;
  * Estimativa de custos;
  * Benefícios esperados para a empresa.
* **Aprovação (Viagens Nacionais):** Deverão ser aprovadas pelo gestor imediato do colaborador.
* **Reservas:** As reservas de passagens, hospedagens e demais serviços deverão ser realizadas pelos canais corporativos definidos pela empresa. Reservas realizadas diretamente pelo colaborador sem autorização prévia poderão não ser reembolsadas.
* **Classe de Voo (se aplicável):** As viagens aéreas deverão ser realizadas em classe econômica (a classe executiva só é autorizada para voos com duração superior a 8 horas ou situações aprovadas previamente pela diretoria).

**2. Regras para Reembolso de Despesas Elegíveis:**
* **Condição geral:** As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.
* **Transporte:** São elegíveis transporte por aplicativo, táxi, transporte público, pedágios e estacionamentos. Caso utilize **veículo próprio** (com autorização), o reembolso será de R$ 1,20 por quilômetro rodado, e você deverá informar origem, destino, quilometragem percorrida e finalidade da viagem.
* **Hospedagem:** Elegível para viagens corporativas aprovadas, respeitando os limites máximos de **R$ 600,00 por diária para Capitais** e **R$ 450,00 por diária para Demais cidades**. Valores superiores exigem aprovação prévia da diretoria ou justificativa excepcional.
* **Alimentação em Viagens:** Limite diário de **R$ 150,00 por dia**. Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização.
* **Reuniões com Clientes (se aplicável):** Para refeições de negócios, encontros comerciais ou atividades de relacionamento institucional, é obrigatório informar: participantes, empresa representada e objetivo da reunião.

## Contexto recuperado

### Contexto 1

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

## **5\. Aprovação**

### **5.1 Viagens Nacionais**

As viagens nacionais deverão ser aprovadas pelo gestor imediato do colaborador.

### **5.2 Viagens Internacionais**

As viagens internacionais exigem aprovação de:

* gestor imediato;  
* diretor da área responsável.

### **5.3 Alterações**

Mudanças significativas no escopo, duração ou custo da viagem deverão ser submetidas a nova aprovação.

## **6\. Reservas e Contratações**

### **6.1 Processo Oficial**

As reservas de passagens, hospedagens e demais serviços deverão ser realizadas pelos canais corporativos definidos pela empresa.

### **6.2 Contratações Diretas**

Reservas realizadas diretamente pelo colaborador sem autorização prévia poderão não ser reembolsadas.

### **6.3 Otimização de Custos**

Sempre que possível deverão ser priorizadas alternativas que conciliem qualidade, segurança e eficiência financeira.

## **7\. Transporte**

### **7.1 Transporte Aéreo**

As viagens aéreas deverão ser realizadas em classe econômica.

### **7.2 Classe Executiva**

A utilização de classe executiva poderá ser autorizada para:

* voos com duração superior a 8 horas;  
* situações aprovadas previamente pela diretoria.

### **7.3 Transporte Terrestre**

São permitidos:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* locação de veículos previamente aprovada.

### **7.4 Veículo Próprio**

A utilização de veículo próprio deverá seguir as regras previstas na Política de Reembolso de Despesas (P08).

# **P09 – Política de Viagens Corporativas**

## **1\. Objetivo**

Esta política estabelece as diretrizes para planejamento, aprovação, realização e prestação de contas de viagens corporativas realizadas em nome da Helm Tech.

O objetivo é garantir que as viagens ocorram de forma segura, eficiente e alinhada às necessidades do negócio, assegurando o uso responsável dos recursos corporativos.

## **2\. Escopo**

Esta política aplica-se a todos os colaboradores da Helm Tech autorizados a realizar viagens a trabalho.

As diretrizes abrangem:

* viagens nacionais;  
* viagens internacionais;  
* participação em eventos;  
* visitas a clientes;  
* treinamentos externos;  
* atividades de representação institucional.

## **3\. Princípios Gerais**

As viagens corporativas deverão:

* possuir finalidade profissional legítima;  
* contribuir para os objetivos da empresa;  
* observar os princípios de economicidade;  
* respeitar as políticas internas vigentes;  
* priorizar alternativas financeiramente adequadas.

## **4\. Planejamento da Viagem**

### **4.1 Antecedência**

As solicitações de viagem deverão ser realizadas com antecedência mínima de 10 dias úteis.

### **4.2 Exceções**

Situações emergenciais poderão ser avaliadas excepcionalmente pela liderança responsável.

### **4.3 Justificativa**

Toda solicitação deverá conter:

* objetivo da viagem;  
* local de destino;  
* período previsto;  
* estimativa de custos;  
* benefícios esperados para a empresa.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 33.45s |
| Context Recall | 0.5000 | 31.04s |
| Faithfulness | 1.0000 | 118.34s |
| Answer Relevancy | 0.7288 | 77.22s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q092

## Pergunta

Posso solicitar reembolso da internet residencial utilizada para trabalho remoto?

## Resposta gerada

Não. De acordo com a base de conhecimento, a internet residencial é considerada uma despesa não elegível e não será reembolsada. 

As despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## Contexto recuperado

### Contexto 1

## **6\. Despesas Não Elegíveis**

Não serão reembolsadas:

* despesas pessoais;  
* internet residencial;  
* energia elétrica;  
* alimentação cotidiana do colaborador;  
* equipamentos pessoais;  
* assinaturas particulares;  
* multas de trânsito;  
* despesas de familiares;  
* entretenimento pessoal;  
* bebidas alcoólicas;  
* compras sem relação com atividades corporativas.

As despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).

## **7\. Comprovantes**

### **7.1 Documentos Aceitos**

Serão aceitos:

* nota fiscal;  
* cupom fiscal contendo identificação do estabelecimento;  
* recibos oficiais;  
* comprovantes emitidos por fornecedores formalmente identificados.

### **7.2 Documentos Não Aceitos**

Não serão aceitos:

* comprovantes ilegíveis;  
* imagens incompletas;  
* comprovantes sem identificação do fornecedor;  
* comprovantes de cartão de crédito sem detalhamento da despesa;  
* documentos alterados ou adulterados.

### **7.3 Conservação**

Os comprovantes deverão ser mantidos pelo colaborador até a conclusão do processo de aprovação.

## **8\. Prazo para Solicitação**

### **8.1 Registro da Despesa**

As despesas deverão ser registradas no HEM em até:

**30 dias corridos após sua realização.**

### **8.2 Solicitações Fora do Prazo**

Solicitações fora do prazo poderão ser recusadas pela área Financeira, salvo situações excepcionais devidamente justificadas.

## **4\. Elegibilidade**

4.1. O enquadramento do colaborador em regime híbrido ou home office será definido com base no endereço residencial cadastrado junto à área de Recursos Humanos.

4.2. Alterações de endereço deverão ser comunicadas formalmente à empresa em até 30 dias após a mudança.

4.3. Mudanças de endereço poderão resultar na alteração do regime de trabalho do colaborador, conforme os critérios estabelecidos nesta política.

4.4. Colaboradores em período de experiência poderão participar do regime correspondente à sua localidade, mediante aprovação do gestor responsável e da área de Recursos Humanos.

## **5\. Local de Trabalho**

5.1. O colaborador deverá exercer suas atividades remotas em local adequado para execução das tarefas profissionais.

5.2. O ambiente de trabalho remoto deverá garantir:

* acesso estável à internet;  
* condições adequadas de ergonomia;  
* proteção das informações corporativas;  
* ausência de riscos à confidencialidade dos dados.

5.3. O trabalho remoto deverá ocorrer preferencialmente dentro do território nacional.

5.4. Solicitações para trabalho remoto em outro país deverão ser avaliadas conjuntamente pelo gestor responsável, Recursos Humanos e área jurídica.

## **5\. Despesas Elegíveis**

### **5.1 Transporte**

São elegíveis:

* transporte por aplicativo;  
* táxi;  
* transporte público;  
* pedágios;  
* estacionamentos.

As despesas deverão estar relacionadas a atividades profissionais previamente autorizadas.

### **5.2 Utilização de Veículo Próprio**

O uso de veículo próprio poderá ser autorizado para deslocamentos corporativos.

Nesses casos, será aplicado reembolso de:

**R$ 1,20 por quilômetro rodado.**

O colaborador deverá informar:

* origem;  
* destino;  
* quilometragem percorrida;  
* finalidade da viagem.

### **5.3 Hospedagem**

Despesas de hospedagem serão elegíveis quando vinculadas a viagens corporativas aprovadas.

Limites máximos:

| Localidade | Limite por Diária |
| :---- | :---- |
| Capitais | R$ 600,00 |
| Demais cidades | R$ 450,00 |

Valores superiores deverão possuir aprovação prévia da diretoria ou justificativa excepcional.

### **5.4 Alimentação em Viagens**

Durante viagens corporativas, o colaborador poderá solicitar reembolso de despesas com alimentação.

Limite diário:

**R$ 150,00 por dia.**

Caso o café da manhã esteja incluído na hospedagem, recomenda-se sua utilização para otimização dos recursos corporativos.

### **5.5 Reuniões com Clientes**

Poderão ser reembolsadas despesas relacionadas a:

* refeições de negócios;  
* encontros comerciais;  
* atividades de relacionamento institucional.

Será obrigatório informar:

* participantes;  
* empresa representada;  
* objetivo da reunião.

### **5.6 Eventos Corporativos**

São elegíveis despesas relacionadas à participação em:

* congressos;  
* feiras;  
* seminários;  
* workshops;  
* conferências.

A participação deverá ter sido previamente aprovada pela liderança responsável.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 23.50s |
| Context Recall | 0.5000 | 29.61s |
| Faithfulness | 0.7500 | 64.31s |
| Answer Relevancy | 0.8681 | 77.20s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q093

## Pergunta

Estou há 4 meses na Helm Tech e vou entrar em licença-maternidade. Posso solicitar o auxílio educação para fazer um MBA?

## Resposta gerada

Não encontrei essa informação na base de conhecimento.

## Contexto recuperado

### Contexto 1

# **P04 – Política de Auxílio Educação e Desenvolvimento Profissional**

## **1\. Objetivo**

A Helm Tech reconhece que o desenvolvimento contínuo de seus colaboradores é um fator essencial para a inovação, competitividade e crescimento sustentável da organização.

Esta política estabelece as diretrizes para concessão de apoio financeiro e institucional voltado à formação acadêmica, certificações profissionais, treinamentos, cursos e demais iniciativas de desenvolvimento profissional alinhadas aos objetivos estratégicos da empresa.

## **2\. Escopo**

Esta política aplica-se aos colaboradores efetivos da Helm Tech que atendam aos critérios de elegibilidade definidos neste documento.

Os benefícios aqui previstos destinam-se exclusivamente a atividades educacionais relacionadas ao desenvolvimento profissional e às necessidades organizacionais da empresa.

## **3\. Princípios Gerais**

A Helm Tech incentiva o aprendizado contínuo por meio dos seguintes princípios:

* desenvolvimento de competências técnicas e comportamentais;  
* fortalecimento da capacidade de inovação;  
* formação de lideranças;  
* atualização profissional permanente;  
* alinhamento entre desenvolvimento individual e necessidades organizacionais.

A concessão do benefício não constitui direito adquirido e estará sujeita à disponibilidade orçamentária e aprovação interna.

## **11\. Horas para Desenvolvimento Profissional**

A Helm Tech poderá conceder até 8 horas mensais para atividades de estudo relacionadas aos programas aprovados.

A utilização deverá ser previamente alinhada com o gestor imediato.

A concessão dessas horas não poderá comprometer as responsabilidades operacionais do colaborador.

## **12\. Programas de Alto Investimento**

A Helm Tech poderá apoiar colaboradores em programas educacionais estratégicos que ultrapassem os limites financeiros previstos nesta política, mediante aprovação da diretoria e disponibilidade orçamentária.

Para iniciativas cujo investimento individual realizado pela empresa ultrapasse R$ 15.000,00, poderá ser exigida a assinatura de instrumento específico estabelecendo responsabilidades, condições de participação e eventuais compromissos relacionados ao benefício concedido.

As condições aplicáveis serão definidas caso a caso e formalizadas previamente à aprovação do investimento.

A participação em programas de alto investimento não garante aprovação automática para futuras solicitações de auxílio educação.

## **4\. Elegibilidade**

Poderão solicitar o benefício os colaboradores que atenderem simultaneamente aos seguintes requisitos:

* possuir no mínimo 6 meses de vínculo empregatício com a Helm Tech;  
* não estar em processo disciplinar ativo;  
* possuir avaliação de desempenho considerada satisfatória no último ciclo avaliativo;  
* obter aprovação formal do gestor imediato;  
* obter aprovação da área de Recursos Humanos.

Solicitações fora desses critérios poderão ser avaliadas excepcionalmente mediante justificativa da liderança executiva.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 25.69s |
| Context Recall | 0.5000 | 28.76s |
| Faithfulness | 0.0000 | 55.06s |
| Answer Relevancy | 0.5273 | 80.79s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q094

## Pergunta

Estou realizando meu PDI e quero fazer uma certificação profissional. Posso usar o auxílio educação para custear essa certificação e relacioná-la ao meu desenvolvimento?

## Resposta gerada

Sim. As certificações profissionais são uma das modalidades elegíveis ao auxílio, desde que sejam reconhecidas pelo mercado e relacionadas às atividades desempenhadas pelo colaborador. 

No entanto, para utilizar o benefício, você deve seguir as regras estabelecidas na política:
1. **Aprovação Prévia:** Toda certificação deverá ser aprovada antes da realização da inscrição (inscrições realizadas sem autorização prévia não serão reembolsadas).
2. **Processo de Solicitação:** O processo deve seguir as etapas de envio da solicitação pelo portal interno, análise da liderança imediata, aprovação do Recursos Humanos, apresentação de documentação comprobatória e processamento do reembolso pela área financeira.
3. **Custos:** A Helm Tech custeará integralmente a primeira tentativa de certificações aprovadas. Em caso de reprovação, novas tentativas são custeadas pelo próprio colaborador.

## Contexto recuperado

### Contexto 1

# **P04 – Política de Auxílio Educação e Desenvolvimento Profissional**

## **1\. Objetivo**

A Helm Tech reconhece que o desenvolvimento contínuo de seus colaboradores é um fator essencial para a inovação, competitividade e crescimento sustentável da organização.

Esta política estabelece as diretrizes para concessão de apoio financeiro e institucional voltado à formação acadêmica, certificações profissionais, treinamentos, cursos e demais iniciativas de desenvolvimento profissional alinhadas aos objetivos estratégicos da empresa.

## **2\. Escopo**

Esta política aplica-se aos colaboradores efetivos da Helm Tech que atendam aos critérios de elegibilidade definidos neste documento.

Os benefícios aqui previstos destinam-se exclusivamente a atividades educacionais relacionadas ao desenvolvimento profissional e às necessidades organizacionais da empresa.

## **3\. Princípios Gerais**

A Helm Tech incentiva o aprendizado contínuo por meio dos seguintes princípios:

* desenvolvimento de competências técnicas e comportamentais;  
* fortalecimento da capacidade de inovação;  
* formação de lideranças;  
* atualização profissional permanente;  
* alinhamento entre desenvolvimento individual e necessidades organizacionais.

A concessão do benefício não constitui direito adquirido e estará sujeita à disponibilidade orçamentária e aprovação interna.

## **5\. Modalidades Elegíveis**

### **5.1 Graduação**

Cursos de graduação reconhecidos pelo Ministério da Educação (MEC) relacionados às áreas de atuação da empresa ou ao plano de carreira do colaborador.

### **5.2 Pós-Graduação**

Cursos de especialização lato sensu relacionados às competências necessárias para o desempenho da função ou desenvolvimento profissional.

### **5.3 MBA**

Programas de Master of Business Administration alinhados aos objetivos profissionais do colaborador e às necessidades organizacionais.

### **5.4 Certificações Profissionais**

São elegíveis certificações reconhecidas pelo mercado e relacionadas às atividades desempenhadas pelo colaborador.

Exemplos incluem:

* AWS;  
* Microsoft Azure;  
* Google Cloud;  
* PMP;  
* Scrum;  
* ITIL;  
* CISSP;  
* Oracle;  
* Salesforce.

A lista não é exaustiva e poderá ser ampliada mediante aprovação.

### **5.5 Cursos de Idiomas**

Cursos de idiomas poderão ser aprovados exclusivamente quando houver relação direta com as atividades desempenhadas pelo colaborador ou com necessidades estratégicas da empresa.

A elegibilidade será analisada caso a caso.

### **5.6 Eventos e Congressos**

Poderão ser subsidiados:

* congressos;  
* seminários;  
* workshops;  
* conferências;  
* treinamentos especializados.

A participação deverá apresentar relevância comprovada para a função ou área de atuação.

## **9\. Certificações Profissionais**

### **9.1 Aprovação Prévia**

Toda certificação deverá ser aprovada antes da realização da inscrição.

Inscrições realizadas sem autorização prévia não serão reembolsadas.

### **9.2 Primeira Tentativa**

A Helm Tech custeará integralmente a primeira tentativa de certificações aprovadas.

### **9.3 Reprovação**

Em caso de reprovação, eventuais novas tentativas serão custeadas pelo próprio colaborador.

### **9.4 Compartilhamento de Conhecimento**

A empresa poderá solicitar que colaboradores certificados compartilhem conhecimentos adquiridos por meio de apresentações internas, workshops ou treinamentos para suas equipes.

## **10\. Solicitação e Reembolso**

O processo de solicitação deverá seguir as etapas abaixo:

1. envio da solicitação pelo portal interno;  
2. análise da liderança imediata;  
3. aprovação do Recursos Humanos;  
4. apresentação de documentação comprobatória;  
5. processamento do reembolso pela área financeira.

Poderão ser exigidos:

* comprovantes de matrícula;  
* comprovantes de pagamento;  
* certificados de conclusão;  
* resultados de certificações;  
* documentos adicionais quando necessários.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 26.72s |
| Context Recall | 0.5000 | 33.39s |
| Faithfulness | 1.0000 | 82.35s |
| Answer Relevancy | 0.7474 | 78.08s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q095

## Pergunta

Meu notebook corporativo foi roubado durante uma viagem de trabalho. Quais são minhas responsabilidades em relação ao equipamento durante a viagem e qual procedimento devo seguir após o roubo?

## Resposta gerada

Com base no contexto fornecido, as suas responsabilidades e os procedimentos a serem seguidos são os seguintes:

**Responsabilidades durante a viagem:**
* Os equipamentos deverão permanecer sob responsabilidade direta do colaborador durante toda a viagem (Seção 12.2).
* Durante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos (Seção 10.3).

**Procedimentos após o roubo:**
* Situações de perda, roubo ou furto deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk (Seção 11.1).
* Nos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente (Seção 11.2).

## Contexto recuperado

### Contexto 1

## **10\. Trabalho Remoto e Internacional**

### **10.1 Trabalho Remoto**

Os equipamentos corporativos poderão ser utilizados em regime remoto, observadas as diretrizes previstas nas políticas da empresa.

### **10.2 Trabalho Internacional**

A utilização dos equipamentos corporativos fora do território nacional dependerá de aprovação prévia do gestor responsável e da área de Tecnologia da Informação.

### **10.3 Segurança**

Durante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos.

## **11\. Perda, Roubo e Furto**

### **11.1 Comunicação Imediata**

Situações de perda, roubo ou furto deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk.

### **11.2 Boletim de Ocorrência**

Nos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente.

### **11.3 Bloqueio de Acessos**

A empresa poderá bloquear acessos corporativos e adotar medidas de proteção dos dados armazenados no equipamento.

## **11\. Viagens Internacionais**

### **11.1 Seguro Viagem**

Toda viagem internacional deverá possuir seguro viagem válido durante todo o período da deslocação.

O custo do seguro será assumido pela empresa.

### **11.2 Documentação**

É responsabilidade do colaborador garantir a regularidade dos documentos necessários para a viagem.

Incluem-se:

* passaporte;  
* vistos;  
* autorizações migratórias;  
* certificados exigidos pelo país de destino.

### **11.3 Legislação Local**

O colaborador deverá respeitar a legislação vigente no país visitado.

## **12\. Equipamentos Corporativos**

### **12.1 Utilização**

A utilização de equipamentos corporativos durante viagens deverá seguir a Política de Uso de Equipamentos Corporativos (P07).

### **12.2 Proteção**

Os equipamentos deverão permanecer sob responsabilidade direta do colaborador durante toda a viagem.

## **13\. Alterações e Cancelamentos**

### **13.1 Comunicação**

Alterações ou cancelamentos deverão ser comunicados imediatamente ao gestor responsável.

### **13.2 Custos**

Custos decorrentes de alterações ou cancelamentos sem justificativa poderão ser analisados individualmente.

## **14\. Situações de Emergência**

Durante a viagem, o colaborador deverá comunicar imediatamente situações que possam impactar:

* sua segurança;  
* a continuidade das atividades;  
* os recursos corporativos;  
* os compromissos profissionais agendados.

# **P07 – Política de Uso de Equipamentos Corporativos**

## **1\. Objetivo**

Esta política estabelece as diretrizes para utilização, conservação, transporte, manutenção e devolução dos equipamentos corporativos disponibilizados pela Helm Tech.

O objetivo é garantir a adequada utilização dos ativos tecnológicos da empresa, protegendo as informações corporativas, assegurando a continuidade operacional e preservando os investimentos realizados pela organização.

## **2\. Escopo**

Esta política aplica-se a:

* colaboradores efetivos;  
* estagiários;  
* terceiros;  
* consultores;  
* fornecedores autorizados que recebam equipamentos corporativos da Helm Tech.

As diretrizes previstas neste documento aplicam-se independentemente do regime de trabalho adotado pelo usuário.

## **3\. Equipamentos Corporativos**

### **3.1 Equipamentos Disponibilizados**

A Helm Tech poderá disponibilizar, conforme a função exercida:

* notebook corporativo;  
* monitor;  
* headset;  
* teclado;  
* mouse;  
* outros equipamentos necessários às atividades profissionais.

A composição do kit poderá variar conforme a necessidade operacional da função.

### **3.2 Propriedade dos Ativos**

Todos os equipamentos fornecidos permanecem como propriedade exclusiva da Helm Tech.

A concessão do equipamento não transfere qualquer direito de propriedade ao usuário.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 26.63s |
| Context Recall | 1.0000 | 60.01s |
| Faithfulness | 1.0000 | 67.83s |
| Answer Relevancy | 0.8289 | 63.60s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q096

## Pergunta

Durante uma viagem comercial, recebi uma planilha com dados de clientes e preciso analisá-la usando uma ferramenta de IA. Quais regras de segurança devo observar para o uso desses dados e quais cuidados devo ter com os recursos corporativos durante a viagem?

## Resposta gerada

Com base no contexto fornecido, as regras e cuidados que você deve observar são:

**Em relação ao uso de Inteligência Artificial:**
* É proibido inserir em qualquer ferramenta de IA generativa dados de clientes.
* Para atividades profissionais, devem ser utilizadas exclusivamente ferramentas aprovadas pela área de Tecnologia da Informação.
* Todo conteúdo gerado por IA deverá ser revisado pelo colaborador antes de sua utilização em atividades corporativas, sendo a responsabilidade final do usuário.

**Em relação aos equipamentos corporativos e viagens:**
* Durante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos.
* A utilização dos equipamentos corporativos fora do território nacional dependerá de aprovação prévia do gestor responsável e da área de Tecnologia da Informação.
* Situações de perda, roubo ou furto de equipamentos deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk.
* Nos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente.

## Contexto recuperado

### Contexto 1

## **10\. Trabalho Remoto e Internacional**

### **10.1 Trabalho Remoto**

Os equipamentos corporativos poderão ser utilizados em regime remoto, observadas as diretrizes previstas nas políticas da empresa.

### **10.2 Trabalho Internacional**

A utilização dos equipamentos corporativos fora do território nacional dependerá de aprovação prévia do gestor responsável e da área de Tecnologia da Informação.

### **10.3 Segurança**

Durante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos.

## **11\. Perda, Roubo e Furto**

### **11.1 Comunicação Imediata**

Situações de perda, roubo ou furto deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk.

### **11.2 Boletim de Ocorrência**

Nos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente.

### **11.3 Bloqueio de Acessos**

A empresa poderá bloquear acessos corporativos e adotar medidas de proteção dos dados armazenados no equipamento.

## **6\. Uso de Inteligência Artificial Generativa**

### **6.1 Objetivo**

A Helm Tech reconhece o potencial das ferramentas de inteligência artificial generativa para aumento de produtividade e inovação.

O uso dessas ferramentas deverá ocorrer de forma responsável e alinhada às diretrizes de segurança da informação.

### **6.2 Ferramentas Corporativas Aprovadas**

Para atividades profissionais deverão ser utilizadas exclusivamente ferramentas aprovadas pela área de Tecnologia da Informação.

A lista de ferramentas homologadas poderá ser atualizada periodicamente.

### **6.3 Informações Proibidas**

É proibido inserir em qualquer ferramenta de IA generativa:

* dados pessoais de colaboradores;  
* dados de clientes;  
* contratos;  
* documentos internos classificados como confidenciais ou restritos;  
* código-fonte proprietário;  
* informações financeiras não públicas;  
* credenciais ou chaves de acesso.

### **6.4 Uso Pessoal**

Ferramentas públicas de IA poderão ser utilizadas para fins de aprendizado pessoal, desde que não sejam compartilhadas informações pertencentes à Helm Tech.

### **6.5 Responsabilidade sobre Conteúdo Gerado**

Todo conteúdo gerado por IA deverá ser revisado pelo colaborador antes de sua utilização em atividades corporativas.

A responsabilidade final pelo conteúdo permanece com o usuário.

## **7\. Uso de Equipamentos Corporativos**

### **7.1 Equipamentos Fornecidos**

Os equipamentos disponibilizados pela empresa destinam-se prioritariamente às atividades profissionais.

### **7.2 Instalação de Software**

A instalação de softwares não homologados deverá ser previamente aprovada pela área de TI.

### **7.3 Uso de Equipamentos Pessoais**

O uso de equipamentos pessoais para acesso a sistemas corporativos dependerá de autorização formal da área de Tecnologia da Informação.

### **7.4 Mídias Removíveis**

A utilização de dispositivos USB ou mídias removíveis deverá observar as regras de segurança definidas pela empresa.

## **8\. Trabalho Remoto e Acesso Seguro**

### **8.1 VPN Corporativa**

O acesso remoto aos sistemas corporativos deverá ocorrer por meio da VPN disponibilizada pela Helm Tech.

### **8.2 Redes Públicas**

É proibido acessar informações corporativas utilizando redes públicas não seguras sem utilização dos mecanismos de proteção disponibilizados pela empresa.

### **8.3 Ambientes Compartilhados**

O colaborador deverá adotar medidas para impedir visualização indevida de informações por terceiros em ambientes compartilhados.

### **8.4 Trabalho Internacional**

O acesso aos sistemas corporativos a partir de outros países deverá seguir as regras previstas na Política de Home Office e Trabalho Híbrido.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 26.66s |
| Context Recall | 1.0000 | 31.58s |
| Faithfulness | 1.0000 | 71.86s |
| Answer Relevancy | 0.8273 | 71.56s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q097

## Pergunta

Tenho nota 4 na avaliação de desempenho e desejo realizar um MBA. Posso solicitar auxílio educação?

## Resposta gerada

Com base no contexto fornecido, não há menção a notas específicas (como nota 4) na avaliação de desempenho. 

Portanto, responderei com base nos critérios de elegibilidade informados: para solicitar o benefício, o colaborador deve atender simultaneamente aos seguintes requisitos:
* possuir no mínimo 6 meses de vínculo empregatício com a Helm Tech;
* não estar em processo disciplinar ativo;
* possuir avaliação de desempenho considerada satisfatória no último ciclo avaliativo;
* obter aprovação formal do gestor imediato;
* obter aprovação da área de Recursos Humanos.

Como a sua avaliação de desempenho foi considerada satisfatória e você atende aos demais requisitos, o MBA é uma modalidade elegível (desde que alinhado aos objetivos profissionais do colaborador e às necessidades organizacionais). Contudo, caso a informação exata sobre a nota 4 seja necessária, informo que:

Não encontrei essa informação na base de conhecimento.

## Contexto recuperado

### Contexto 1

## **5\. Modalidades Elegíveis**

### **5.1 Graduação**

Cursos de graduação reconhecidos pelo Ministério da Educação (MEC) relacionados às áreas de atuação da empresa ou ao plano de carreira do colaborador.

### **5.2 Pós-Graduação**

Cursos de especialização lato sensu relacionados às competências necessárias para o desempenho da função ou desenvolvimento profissional.

### **5.3 MBA**

Programas de Master of Business Administration alinhados aos objetivos profissionais do colaborador e às necessidades organizacionais.

### **5.4 Certificações Profissionais**

São elegíveis certificações reconhecidas pelo mercado e relacionadas às atividades desempenhadas pelo colaborador.

Exemplos incluem:

* AWS;  
* Microsoft Azure;  
* Google Cloud;  
* PMP;  
* Scrum;  
* ITIL;  
* CISSP;  
* Oracle;  
* Salesforce.

A lista não é exaustiva e poderá ser ampliada mediante aprovação.

### **5.5 Cursos de Idiomas**

Cursos de idiomas poderão ser aprovados exclusivamente quando houver relação direta com as atividades desempenhadas pelo colaborador ou com necessidades estratégicas da empresa.

A elegibilidade será analisada caso a caso.

### **5.6 Eventos e Congressos**

Poderão ser subsidiados:

* congressos;  
* seminários;  
* workshops;  
* conferências;  
* treinamentos especializados.

A participação deverá apresentar relevância comprovada para a função ou área de atuação.

## **4\. Elegibilidade**

Poderão solicitar o benefício os colaboradores que atenderem simultaneamente aos seguintes requisitos:

* possuir no mínimo 6 meses de vínculo empregatício com a Helm Tech;  
* não estar em processo disciplinar ativo;  
* possuir avaliação de desempenho considerada satisfatória no último ciclo avaliativo;  
* obter aprovação formal do gestor imediato;  
* obter aprovação da área de Recursos Humanos.

Solicitações fora desses critérios poderão ser avaliadas excepcionalmente mediante justificativa da liderança executiva.

# **P04 – Política de Auxílio Educação e Desenvolvimento Profissional**

## **1\. Objetivo**

A Helm Tech reconhece que o desenvolvimento contínuo de seus colaboradores é um fator essencial para a inovação, competitividade e crescimento sustentável da organização.

Esta política estabelece as diretrizes para concessão de apoio financeiro e institucional voltado à formação acadêmica, certificações profissionais, treinamentos, cursos e demais iniciativas de desenvolvimento profissional alinhadas aos objetivos estratégicos da empresa.

## **2\. Escopo**

Esta política aplica-se aos colaboradores efetivos da Helm Tech que atendam aos critérios de elegibilidade definidos neste documento.

Os benefícios aqui previstos destinam-se exclusivamente a atividades educacionais relacionadas ao desenvolvimento profissional e às necessidades organizacionais da empresa.

## **3\. Princípios Gerais**

A Helm Tech incentiva o aprendizado contínuo por meio dos seguintes princípios:

* desenvolvimento de competências técnicas e comportamentais;  
* fortalecimento da capacidade de inovação;  
* formação de lideranças;  
* atualização profissional permanente;  
* alinhamento entre desenvolvimento individual e necessidades organizacionais.

A concessão do benefício não constitui direito adquirido e estará sujeita à disponibilidade orçamentária e aprovação interna.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 25.32s |
| Context Recall | 0.6667 | 33.28s |
| Faithfulness | 1.0000 | 91.60s |
| Answer Relevancy | 0.7340 | 84.84s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q098

## Pergunta

Um colaborador desligado mantém acesso aos sistemas corporativos até devolver o notebook?

## Resposta gerada

Não encontrei essa informação na base de conhecimento.

## Contexto recuperado

### Contexto 1

## **10\. Trabalho Remoto e Internacional**

### **10.1 Trabalho Remoto**

Os equipamentos corporativos poderão ser utilizados em regime remoto, observadas as diretrizes previstas nas políticas da empresa.

### **10.2 Trabalho Internacional**

A utilização dos equipamentos corporativos fora do território nacional dependerá de aprovação prévia do gestor responsável e da área de Tecnologia da Informação.

### **10.3 Segurança**

Durante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos.

## **11\. Perda, Roubo e Furto**

### **11.1 Comunicação Imediata**

Situações de perda, roubo ou furto deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk.

### **11.2 Boletim de Ocorrência**

Nos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente.

### **11.3 Bloqueio de Acessos**

A empresa poderá bloquear acessos corporativos e adotar medidas de proteção dos dados armazenados no equipamento.

## **7\. Uso de Equipamentos Corporativos**

### **7.1 Equipamentos Fornecidos**

Os equipamentos disponibilizados pela empresa destinam-se prioritariamente às atividades profissionais.

### **7.2 Instalação de Software**

A instalação de softwares não homologados deverá ser previamente aprovada pela área de TI.

### **7.3 Uso de Equipamentos Pessoais**

O uso de equipamentos pessoais para acesso a sistemas corporativos dependerá de autorização formal da área de Tecnologia da Informação.

### **7.4 Mídias Removíveis**

A utilização de dispositivos USB ou mídias removíveis deverá observar as regras de segurança definidas pela empresa.

## **8\. Trabalho Remoto e Acesso Seguro**

### **8.1 VPN Corporativa**

O acesso remoto aos sistemas corporativos deverá ocorrer por meio da VPN disponibilizada pela Helm Tech.

### **8.2 Redes Públicas**

É proibido acessar informações corporativas utilizando redes públicas não seguras sem utilização dos mecanismos de proteção disponibilizados pela empresa.

### **8.3 Ambientes Compartilhados**

O colaborador deverá adotar medidas para impedir visualização indevida de informações por terceiros em ambientes compartilhados.

### **8.4 Trabalho Internacional**

O acesso aos sistemas corporativos a partir de outros países deverá seguir as regras previstas na Política de Home Office e Trabalho Híbrido.

## **12\. Danos aos Equipamentos**

### **12.1 Desgaste Natural**

Danos decorrentes do uso normal dos equipamentos serão tratados como responsabilidade da empresa.

### **12.2 Danos Acidentais**

Situações acidentais deverão ser reportadas imediatamente para avaliação técnica.

### **12.3 Negligência**

Casos de negligência ou uso inadequado poderão ser analisados conjuntamente pelas áreas de Recursos Humanos, Tecnologia da Informação e liderança responsável.

## **13\. Manutenção e Suporte**

### **13.1 Solicitação de Suporte**

Problemas técnicos deverão ser registrados no Helm Service Desk.

### **13.2 Equipamentos Reserva**

A disponibilidade de equipamentos substitutos dependerá do estoque existente e da criticidade da atividade desempenhada pelo colaborador.

### **13.3 Atualizações**

A área de Tecnologia da Informação poderá realizar atualizações, correções e intervenções técnicas sempre que necessário.

## **14\. Devolução de Equipamentos**

### **14.1 Situações Aplicáveis**

A devolução dos equipamentos será obrigatória em situações como:

* desligamento;  
* substituição de equipamentos;  
* transferência de ativos;  
* solicitação formal da empresa.

### **14.2 Prazo**

Os equipamentos deverão ser devolvidos nas condições em que se encontrarem, acompanhados dos acessórios fornecidos.

### **14.3 Conferência**

A devolução será registrada no Helm Asset Manager para atualização do inventário corporativo.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 29.53s |
| Context Recall | 1.0000 | 37.85s |
| Faithfulness | 0.0000 | 47.39s |
| Answer Relevancy | 0.5235 | 79.08s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q099

## Pergunta

Posso compartilhar minha senha com um colega para que ele utilize meu notebook corporativo durante minhas férias?

## Resposta gerada

Não, você não pode compartilhar sua senha. 

De acordo com a base de conhecimento, é **proibido compartilhar** senhas, usuários, tokens, códigos de autenticação e certificados digitais. Além disso, toda atividade realizada por uma credencial será atribuída ao seu titular.

## Contexto recuperado

### Contexto 1

## **10\. Trabalho Remoto e Internacional**

### **10.1 Trabalho Remoto**

Os equipamentos corporativos poderão ser utilizados em regime remoto, observadas as diretrizes previstas nas políticas da empresa.

### **10.2 Trabalho Internacional**

A utilização dos equipamentos corporativos fora do território nacional dependerá de aprovação prévia do gestor responsável e da área de Tecnologia da Informação.

### **10.3 Segurança**

Durante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos.

## **11\. Perda, Roubo e Furto**

### **11.1 Comunicação Imediata**

Situações de perda, roubo ou furto deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk.

### **11.2 Boletim de Ocorrência**

Nos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente.

### **11.3 Bloqueio de Acessos**

A empresa poderá bloquear acessos corporativos e adotar medidas de proteção dos dados armazenados no equipamento.

## **10\. Acessos Privilegiados**

### **10.1 Definição**

São considerados acessos privilegiados aqueles que permitem administração de sistemas, infraestrutura ou recursos críticos.

### **10.2 Contas Separadas**

Usuários com privilégios administrativos deverão possuir:

* uma conta de uso comum;  
* uma conta administrativa dedicada.

### **10.3 Uso Restrito**

Contas administrativas deverão ser utilizadas exclusivamente para atividades administrativas.

### **10.4 MFA Obrigatório**

A autenticação multifator é obrigatória para todos os acessos privilegiados.

### **10.5 Registro de Atividades**

Atividades realizadas por contas administrativas poderão ser registradas, monitoradas e auditadas pela área de Segurança da Informação.

## **11\. Compartilhamento de Credenciais**

### **11.1 Proibição**

É proibido compartilhar:

* usuários;  
* senhas;  
* tokens;  
* códigos de autenticação;  
* certificados digitais.

### **11.2 Responsabilidade**

Toda atividade realizada por uma credencial será atribuída ao seu titular.

## **12\. Desligamento e Revogação de Acessos**

### **12.1 Desligamento de Colaboradores**

Os acessos deverão ser revogados imediatamente após o desligamento do colaborador.

### **12.2 Comunicação**

O Recursos Humanos deverá comunicar o desligamento à área de Tecnologia da Informação assim que o processo for formalizado.

### **12.3 Terceiros**

Ao término de contratos ou projetos, os acessos concedidos deverão ser removidos imediatamente.

## **7\. Uso de Equipamentos Corporativos**

### **7.1 Equipamentos Fornecidos**

Os equipamentos disponibilizados pela empresa destinam-se prioritariamente às atividades profissionais.

### **7.2 Instalação de Software**

A instalação de softwares não homologados deverá ser previamente aprovada pela área de TI.

### **7.3 Uso de Equipamentos Pessoais**

O uso de equipamentos pessoais para acesso a sistemas corporativos dependerá de autorização formal da área de Tecnologia da Informação.

### **7.4 Mídias Removíveis**

A utilização de dispositivos USB ou mídias removíveis deverá observar as regras de segurança definidas pela empresa.

## **8\. Trabalho Remoto e Acesso Seguro**

### **8.1 VPN Corporativa**

O acesso remoto aos sistemas corporativos deverá ocorrer por meio da VPN disponibilizada pela Helm Tech.

### **8.2 Redes Públicas**

É proibido acessar informações corporativas utilizando redes públicas não seguras sem utilização dos mecanismos de proteção disponibilizados pela empresa.

### **8.3 Ambientes Compartilhados**

O colaborador deverá adotar medidas para impedir visualização indevida de informações por terceiros em ambientes compartilhados.

### **8.4 Trabalho Internacional**

O acesso aos sistemas corporativos a partir de outros países deverá seguir as regras previstas na Política de Home Office e Trabalho Híbrido.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 24.58s |
| Context Recall | 0.5000 | 33.68s |
| Faithfulness | 1.0000 | 58.37s |
| Answer Relevancy | 0.8165 | 79.54s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q100

## Pergunta

Durante uma viagem corporativa, recebi um e-mail suspeito solicitando dados de clientes e estou pensando em utilizar uma ferramenta de IA para analisar a mensagem e os dados antes de tomar uma decisão. Como devo proceder?

## Resposta gerada

Com base no contexto fornecido, você deve proceder da seguinte forma:

1. **Sobre o e-mail suspeito (Incidente de Segurança):** O recebimento de uma tentativa de phishing é considerado um incidente de segurança e **todo incidente deverá ser reportado à equipe de Segurança da Informação em até 24 horas** após sua identificação.
2. **Sobre o uso de Inteligência Artificial:** 
   * Para atividades profissionais, devem ser utilizadas **exclusivamente ferramentas aprovadas pela área de Tecnologia da Informação**.
   * É **proibido inserir** em qualquer ferramenta de IA generativa dados de clientes, documentos internos classificados como confidenciais ou restritos, entre outras informações listadas.
   * Ferramentas públicas de IA só podem ser usadas para fins de aprendizado pessoal, desde que não sejam compartilhadas informações pertencentes à Helm Tech.
   * Além disso, todo conteúdo gerado por IA deve ser revisado pelo colaborador, sendo a responsabilidade final pelo conteúdo do usuário.

## Contexto recuperado

### Contexto 1

## **6\. Uso de Inteligência Artificial Generativa**

### **6.1 Objetivo**

A Helm Tech reconhece o potencial das ferramentas de inteligência artificial generativa para aumento de produtividade e inovação.

O uso dessas ferramentas deverá ocorrer de forma responsável e alinhada às diretrizes de segurança da informação.

### **6.2 Ferramentas Corporativas Aprovadas**

Para atividades profissionais deverão ser utilizadas exclusivamente ferramentas aprovadas pela área de Tecnologia da Informação.

A lista de ferramentas homologadas poderá ser atualizada periodicamente.

### **6.3 Informações Proibidas**

É proibido inserir em qualquer ferramenta de IA generativa:

* dados pessoais de colaboradores;  
* dados de clientes;  
* contratos;  
* documentos internos classificados como confidenciais ou restritos;  
* código-fonte proprietário;  
* informações financeiras não públicas;  
* credenciais ou chaves de acesso.

### **6.4 Uso Pessoal**

Ferramentas públicas de IA poderão ser utilizadas para fins de aprendizado pessoal, desde que não sejam compartilhadas informações pertencentes à Helm Tech.

### **6.5 Responsabilidade sobre Conteúdo Gerado**

Todo conteúdo gerado por IA deverá ser revisado pelo colaborador antes de sua utilização em atividades corporativas.

A responsabilidade final pelo conteúdo permanece com o usuário.

## **10\. Trabalho Remoto e Internacional**

### **10.1 Trabalho Remoto**

Os equipamentos corporativos poderão ser utilizados em regime remoto, observadas as diretrizes previstas nas políticas da empresa.

### **10.2 Trabalho Internacional**

A utilização dos equipamentos corporativos fora do território nacional dependerá de aprovação prévia do gestor responsável e da área de Tecnologia da Informação.

### **10.3 Segurança**

Durante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos.

## **11\. Perda, Roubo e Furto**

### **11.1 Comunicação Imediata**

Situações de perda, roubo ou furto deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk.

### **11.2 Boletim de Ocorrência**

Nos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente.

### **11.3 Bloqueio de Acessos**

A empresa poderá bloquear acessos corporativos e adotar medidas de proteção dos dados armazenados no equipamento.

## **9\. Compartilhamento e Armazenamento de Informações**

### **9.1 Plataformas Autorizadas**

Informações corporativas deverão ser armazenadas apenas em plataformas aprovadas pela empresa.

### **9.2 Contas Pessoais**

É proibido:

* encaminhar arquivos corporativos para contas pessoais;  
* armazenar documentos corporativos em serviços pessoais de armazenamento;  
* compartilhar documentos internos por meios não autorizados.

### **9.3 Compartilhamento Externo**

O compartilhamento de informações com terceiros deverá respeitar a classificação da informação e as autorizações necessárias.

## **10\. Incidentes de Segurança**

### **10.1 Definição**

Consideram-se incidentes de segurança:

* tentativas de phishing;  
* vazamentos de dados;  
* acessos não autorizados;  
* perda ou roubo de equipamentos;  
* exposição indevida de informações;  
* infecção por malware.

### **10.2 Comunicação**

Todo incidente deverá ser reportado à equipe de Segurança da Informação em até 24 horas após sua identificação.

### **10.3 Investigação**

A empresa poderá conduzir investigações internas para identificação de causas e impactos relacionados ao incidente.

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 24.09s |
| Context Recall | 1.0000 | 29.52s |
| Faithfulness | 1.0000 | 67.19s |
| Answer Relevancy | 0.6676 | 78.37s |

## Justificativas do evaluator

### Context Precision

_Nenhuma justificativa retornada pelo Ragas._

### Context Recall

_Nenhuma justificativa retornada pelo Ragas._

### Faithfulness

_Nenhuma justificativa retornada pelo Ragas._

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

