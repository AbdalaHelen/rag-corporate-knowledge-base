# C2 — Avaliação RAGAS

## Configuração

- **Arquitetura:** `C2`
- **Evaluator:** `gpt-5-nano`
- **Embedding:** `gemini-embedding-001`
- **Ragas:** `0.4.3`
- **Dataset:** `Golden Dataset v1.0`
- **Métricas:** Context Precision, Context Recall, Faithfulness, Answer Relevancy

---

# Q019

## Pergunta

É necessário apresentar comprovante de matrícula para dependentes entre 18 e 21 anos?

## Resposta gerada

Sim. Para dependentes entre 18 e 21 anos é obrigatória a apresentação anual de comprovante de matrícula em instituição de ensino reconhecida pelo Ministério da Educação (MEC).

## Contextos recuperados

### Contexto 1

{'document_id': 'P03', 'content': '## **5\\. Plano de Saúde**\n\n### **5.1 Cobertura**\n\nA Helm Tech oferece plano de saúde nacional aos colaboradores elegíveis.\n\nA cobertura contempla consultas médicas, exames, internações, procedimentos ambulatoriais e demais serviços previstos no contrato firmado com a operadora.\n\n### **5.2 Dependentes Elegíveis**\n\nPoderão ser incluídos como dependentes:\n\n* cônjuge;  \n* companheiro(a) em união estável;  \n* filhos biológicos;  \n* filhos adotivos;  \n* enteados legalmente reconhecidos.\n\n### **5.3 Limite de Idade dos Filhos**\n\nFilhos poderão permanecer como dependentes até 21 anos de idade.\n\nPara dependentes entre 18 e 21 anos será obrigatória a apresentação anual de comprovante de matrícula em instituição de ensino reconhecida pelo Ministério da Educação (MEC).\n\nA ausência de comprovação poderá resultar na exclusão do dependente do benefício.\n\n### **5.4 Inclusão de Dependentes**\n\nSolicitações de inclusão decorrentes de casamento, união estável, nascimento ou adoção deverão ser realizadas em até 30 dias após o evento.\n\nApós esse prazo, novas inclusões somente poderão ocorrer durante a campanha anual de benefícios ou mediante autorização excepcional do Recursos Humanos.\n\n### **5.5 Exclusão de Dependentes**\n\nA exclusão poderá ocorrer:\n\n* por solicitação do colaborador;  \n* pela perda da elegibilidade;  \n* por encerramento do vínculo empregatício.\n\n### **5.6 Coparticipação**\n\nConsultas médicas e exames simples estarão sujeitos à coparticipação de 20%.\n\nInternações, cirurgias e procedimentos de alta complexidade não possuem coparticipação.', 'metadata': {'source': 'P03 – Política de Benefícios e Bem-Estar Corporativo.md', 'chunk_id': 'P03_002', 'document_id': 'P03', 'chunk_number': 2}}

### Contexto 2

{'document_id': 'P04', 'content': '## **5\\. Modalidades Elegíveis**\n\n### **5.1 Graduação**\n\nCursos de graduação reconhecidos pelo Ministério da Educação (MEC) relacionados às áreas de atuação da empresa ou ao plano de carreira do colaborador.\n\n### **5.2 Pós-Graduação**\n\nCursos de especialização lato sensu relacionados às competências necessárias para o desempenho da função ou desenvolvimento profissional.\n\n### **5.3 MBA**\n\nProgramas de Master of Business Administration alinhados aos objetivos profissionais do colaborador e às necessidades organizacionais.\n\n### **5.4 Certificações Profissionais**\n\nSão elegíveis certificações reconhecidas pelo mercado e relacionadas às atividades desempenhadas pelo colaborador.\n\nExemplos incluem:\n\n* AWS;  \n* Microsoft Azure;  \n* Google Cloud;  \n* PMP;  \n* Scrum;  \n* ITIL;  \n* CISSP;  \n* Oracle;  \n* Salesforce.\n\nA lista não é exaustiva e poderá ser ampliada mediante aprovação.\n\n### **5.5 Cursos de Idiomas**\n\nCursos de idiomas poderão ser aprovados exclusivamente quando houver relação direta com as atividades desempenhadas pelo colaborador ou com necessidades estratégicas da empresa.\n\nA elegibilidade será analisada caso a caso.\n\n### **5.6 Eventos e Congressos**\n\nPoderão ser subsidiados:\n\n* congressos;  \n* seminários;  \n* workshops;  \n* conferências;  \n* treinamentos especializados.\n\nA participação deverá apresentar relevância comprovada para a função ou área de atuação.', 'metadata': {'chunk_number': 2, 'document_id': 'P04', 'source': 'P04 – Política de Auxílio Educação e Desenvolvimento Profissional.md', 'chunk_id': 'P04_002'}}

### Contexto 3

{'document_id': 'P08', 'content': '## **6\\. Despesas Não Elegíveis**\n\nNão serão reembolsadas:\n\n* despesas pessoais;  \n* internet residencial;  \n* energia elétrica;  \n* alimentação cotidiana do colaborador;  \n* equipamentos pessoais;  \n* assinaturas particulares;  \n* multas de trânsito;  \n* despesas de familiares;  \n* entretenimento pessoal;  \n* bebidas alcoólicas;  \n* compras sem relação com atividades corporativas.\n\nAs despesas de home office já são contempladas pelos benefícios previstos na Política de Benefícios e Bem-Estar Corporativo (P03).\n\n## **7\\. Comprovantes**\n\n### **7.1 Documentos Aceitos**\n\nSerão aceitos:\n\n* nota fiscal;  \n* cupom fiscal contendo identificação do estabelecimento;  \n* recibos oficiais;  \n* comprovantes emitidos por fornecedores formalmente identificados.\n\n### **7.2 Documentos Não Aceitos**\n\nNão serão aceitos:\n\n* comprovantes ilegíveis;  \n* imagens incompletas;  \n* comprovantes sem identificação do fornecedor;  \n* comprovantes de cartão de crédito sem detalhamento da despesa;  \n* documentos alterados ou adulterados.\n\n### **7.3 Conservação**\n\nOs comprovantes deverão ser mantidos pelo colaborador até a conclusão do processo de aprovação.\n\n## **8\\. Prazo para Solicitação**\n\n### **8.1 Registro da Despesa**\n\nAs despesas deverão ser registradas no HEM em até:\n\n**30 dias corridos após sua realização.**\n\n### **8.2 Solicitações Fora do Prazo**\n\nSolicitações fora do prazo poderão ser recusadas pela área Financeira, salvo situações excepcionais devidamente justificadas.', 'metadata': {'chunk_number': 3, 'chunk_id': 'P08_003', 'source': 'P08 – Política de Reembolso de Despesas.md', 'document_id': 'P08'}}

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 72.51s |
| Context Recall | 1.0000 | 27.46s |
| Faithfulness | 0.6667 | 52.65s |
| Answer Relevancy | 0.8835 | 64.13s |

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

# Q045

## Pergunta

Recebi um e-mail solicitando minha senha corporativa. Posso informar?

## Resposta gerada

Não encontrei essa informação na base de conhecimento.

## Contextos recuperados

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | ERRO | 0.00s |
| Context Recall | ERRO | 0.00s |
| Faithfulness | ERRO | 0.00s |
| Answer Relevancy | 0.5402 | 76.27s |

## Justificativas do evaluator

### Context Precision

ERRO: ValueError: retrieved_contexts cannot be empty

### Context Recall

ERRO: ValueError: retrieved_contexts cannot be empty

### Faithfulness

ERRO: ValueError: retrieved_contexts is missing. Please add retrieved_contexts to the test sample.

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

# Q051

## Pergunta

Quanto tempo leva para desbloquear uma conta?

## Resposta gerada

O prazo máximo para o desbloqueio de conta é de 4 horas úteis (considerando solicitações completas e devidamente aprovadas).

## Contextos recuperados

### Contexto 1

{'document_id': 'PR01', 'content': '## **7\\. Implementação**\n\nApós aprovação, a equipe responsável executará a configuração solicitada.\n\nAs atividades poderão incluir:\n\n* criação de usuários;  \n* inclusão em grupos;  \n* atribuição de permissões;  \n* ativação de MFA;  \n* criação de contas administrativas.\n\nApós conclusão, o chamado será atualizado no sistema.\n\n## **8\\. Níveis de Serviço (SLA)**\n\nOs prazos abaixo consideram solicitações completas e devidamente aprovadas.\n\n| Tipo de Solicitação | Prazo Máximo |\n| :---- | :---- |\n| Reset de Senha | 4 horas úteis |\n| Desbloqueio de Conta | 4 horas úteis |\n| Novo Acesso | 2 dias úteis |\n| Alteração de Perfil | 2 dias úteis |\n| Remoção de Acesso | 1 dia útil |\n| Acesso Temporário | 2 dias úteis |\n| Acesso Privilegiado | 5 dias úteis |\n\nDemandas de alta complexidade poderão exigir prazo adicional.\n\n## **9\\. Acompanhamento**\n\nO solicitante poderá acompanhar o chamado diretamente pelo Helm Service Desk.\n\nSerão disponibilizadas informações como:\n\n* número do chamado;  \n* responsável atual;  \n* status;  \n* aprovações pendentes;  \n* histórico de atividades;  \n* comentários registrados.\n\n## **10\\. Cancelamento**\n\nChamados poderão ser cancelados:\n\n* pelo solicitante;  \n* pelo gestor responsável;  \n* pela equipe de Tecnologia da Informação.\n\nO cancelamento poderá ocorrer quando:\n\n* a demanda deixar de ser necessária;  \n* forem identificadas informações inconsistentes;  \n* não houver retorno do solicitante após solicitação de esclarecimentos.', 'metadata': {'source': 'PR01 – Procedimento de Solicitação de Acessos via Helm Service Desk (HSD).md', 'chunk_number': 3, 'chunk_id': 'PR01_003', 'document_id': 'PR01'}}

### Contexto 2

{'document_id': 'P06', 'content': '## **7\\. Alteração de Perfil de Acesso**\n\n### **7.1 Mudança de Função**\n\nMudanças de cargo ou área poderão resultar em revisão dos acessos concedidos.\n\n### **7.2 Promoções**\n\nPromoções não garantem manutenção automática dos acessos anteriormente concedidos.\n\nTodos os privilégios deverão ser reavaliados conforme a nova função.\n\n### **7.3 Transferências Internas**\n\nEm transferências internas, os acessos incompatíveis com a nova posição deverão ser removidos.\n\n## **8\\. Revisão Periódica de Acessos**\n\n### **8.1 Revisão Trimestral**\n\nA Helm Tech realizará revisões trimestrais dos acessos corporativos.\n\n### **8.2 Responsabilidades**\n\nOs gestores e proprietários dos sistemas deverão validar:\n\n* necessidade do acesso;  \n* nível de privilégio;  \n* aderência à função exercida.\n\n### **8.3 Correções**\n\nAcessos considerados inadequados deverão ser removidos ou ajustados imediatamente após a revisão.\n\n## **9\\. Contas Inativas**\n\n### **9.1 Definição**\n\nSerão consideradas inativas as contas sem utilização por período superior a 90 dias consecutivos.\n\n### **9.2 Bloqueio**\n\nContas inativas poderão ser bloqueadas automaticamente pela área de Tecnologia da Informação.\n\n### **9.3 Reativação**\n\nA reativação dependerá de solicitação formal registrada no Helm Service Desk e validação das áreas responsáveis.', 'metadata': {'chunk_number': 3, 'chunk_id': 'P06_003', 'document_id': 'P06', 'source': 'P06 – Política de Acesso a Sistemas e Gestão de Credenciais.md'}}

### Contexto 3

{'document_id': 'PR01', 'content': '## **5\\. Processo de Solicitação**\n\n### **5.1 Abertura do Chamado**\n\nO solicitante deverá:\n\n1. acessar o Helm Service Desk;  \n2. selecionar a categoria adequada;  \n3. informar o sistema desejado;  \n4. preencher a justificativa de negócio;  \n5. informar prazo necessário, quando aplicável;  \n6. anexar documentos complementares, caso necessário.\n\n### **5.2 Informações Obrigatórias**\n\nToda solicitação deverá conter:\n\n* nome do usuário que receberá o acesso;  \n* sistema solicitado;  \n* perfil desejado;  \n* justificativa;  \n* gestor responsável.\n\nSolicitações incompletas poderão ser devolvidas para correção.\n\n## **6\\. Fluxo de Aprovação**\n\n### **6.1 Aprovação do Gestor**\n\nO gestor responsável deverá validar:\n\n* necessidade do acesso;  \n* compatibilidade com as atividades desempenhadas;  \n* aderência às responsabilidades do usuário.\n\n### **6.2 Aprovação do Proprietário do Sistema**\n\nQuando aplicável, o proprietário do sistema deverá aprovar:\n\n* perfil solicitado;  \n* nível de privilégio;  \n* acesso às informações contidas no sistema.\n\n### **6.3 Segurança da Informação**\n\nSolicitações relacionadas a:\n\n* acessos privilegiados;  \n* informações restritas;  \n* ambientes críticos;\n\npoderão exigir aprovação adicional da área de Segurança da Informação.', 'metadata': {'chunk_number': 2, 'document_id': 'PR01', 'chunk_id': 'PR01_002', 'source': 'PR01 – Procedimento de Solicitação de Acessos via Helm Service Desk (HSD).md'}}

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 68.59s |
| Context Recall | 1.0000 | 26.27s |
| Faithfulness | 0.6667 | 55.66s |
| Answer Relevancy | 0.9341 | 59.29s |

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

# Q057

## Pergunta

Fui promovido e preciso de novos acessos. O que devo fazer?

## Resposta gerada

De acordo com o contexto fornecido, em casos de promoção, os privilégios deverão ser reavaliados conforme a nova função (pois promoções não garantem a manutenção automática dos acessos anteriormente concedidos). 

Para solicitar novos acessos, você deve seguir o procedimento de solicitação padrão:
1. Acessar o Helm Service Desk (HSD);
2. Selecionar a categoria adequada;
3. Informar o sistema desejado;
4. Preencher a justificativa de negócio;
5. Informar o prazo necessário, quando aplicável;
6. Anexar documentos complementares, caso necessário.

Toda solicitação deverá conter obrigatoriamente: o nome do usuário que receberá o acesso, o sistema solicitado, o perfil desejado, a justificativa e o gestor responsável.

## Contextos recuperados

### Contexto 1

{'document_id': 'PR01', 'content': '# **PR01 – Procedimento de Solicitação de Acessos via Helm Service Desk (HSD)**\n\n## **1\\. Objetivo**\n\nEste procedimento estabelece o fluxo operacional para solicitação, aprovação, implementação, acompanhamento e encerramento de demandas relacionadas à gestão de acessos e credenciais na Helm Tech.\n\nO objetivo é garantir que todas as solicitações sejam tratadas de forma padronizada, rastreável e alinhada às diretrizes definidas na Política de Acesso a Sistemas e Gestão de Credenciais (P06).\n\n## **2\\. Escopo**\n\nEste procedimento aplica-se a:\n\n* colaboradores efetivos;  \n* estagiários;  \n* terceiros;  \n* consultores;  \n* fornecedores autorizados;  \n* gestores responsáveis por solicitações de acesso.\n\nO procedimento abrange todas as solicitações relacionadas aos sistemas corporativos da Helm Tech.\n\n## **3\\. Sistema Utilizado**\n\nTodas as solicitações deverão ser registradas exclusivamente por meio do sistema Helm Service Desk (HSD).\n\nO acesso ao sistema deverá ser realizado utilizando as credenciais corporativas do usuário.\n\nSolicitações realizadas por e-mail, aplicativos de mensagens, ligações telefônicas ou outros canais não oficiais poderão ser recusadas e redirecionadas para abertura formal no HSD.', 'metadata': {'document_id': 'PR01', 'chunk_number': 0, 'chunk_id': 'PR01_000', 'source': 'PR01 – Procedimento de Solicitação de Acessos via Helm Service Desk (HSD).md'}}

### Contexto 2

{'document_id': 'PR01', 'content': '## **5\\. Processo de Solicitação**\n\n### **5.1 Abertura do Chamado**\n\nO solicitante deverá:\n\n1. acessar o Helm Service Desk;  \n2. selecionar a categoria adequada;  \n3. informar o sistema desejado;  \n4. preencher a justificativa de negócio;  \n5. informar prazo necessário, quando aplicável;  \n6. anexar documentos complementares, caso necessário.\n\n### **5.2 Informações Obrigatórias**\n\nToda solicitação deverá conter:\n\n* nome do usuário que receberá o acesso;  \n* sistema solicitado;  \n* perfil desejado;  \n* justificativa;  \n* gestor responsável.\n\nSolicitações incompletas poderão ser devolvidas para correção.\n\n## **6\\. Fluxo de Aprovação**\n\n### **6.1 Aprovação do Gestor**\n\nO gestor responsável deverá validar:\n\n* necessidade do acesso;  \n* compatibilidade com as atividades desempenhadas;  \n* aderência às responsabilidades do usuário.\n\n### **6.2 Aprovação do Proprietário do Sistema**\n\nQuando aplicável, o proprietário do sistema deverá aprovar:\n\n* perfil solicitado;  \n* nível de privilégio;  \n* acesso às informações contidas no sistema.\n\n### **6.3 Segurança da Informação**\n\nSolicitações relacionadas a:\n\n* acessos privilegiados;  \n* informações restritas;  \n* ambientes críticos;\n\npoderão exigir aprovação adicional da área de Segurança da Informação.', 'metadata': {'chunk_number': 2, 'chunk_id': 'PR01_002', 'source': 'PR01 – Procedimento de Solicitação de Acessos via Helm Service Desk (HSD).md', 'document_id': 'PR01'}}

### Contexto 3

{'document_id': 'P06', 'content': '## **7\\. Alteração de Perfil de Acesso**\n\n### **7.1 Mudança de Função**\n\nMudanças de cargo ou área poderão resultar em revisão dos acessos concedidos.\n\n### **7.2 Promoções**\n\nPromoções não garantem manutenção automática dos acessos anteriormente concedidos.\n\nTodos os privilégios deverão ser reavaliados conforme a nova função.\n\n### **7.3 Transferências Internas**\n\nEm transferências internas, os acessos incompatíveis com a nova posição deverão ser removidos.\n\n## **8\\. Revisão Periódica de Acessos**\n\n### **8.1 Revisão Trimestral**\n\nA Helm Tech realizará revisões trimestrais dos acessos corporativos.\n\n### **8.2 Responsabilidades**\n\nOs gestores e proprietários dos sistemas deverão validar:\n\n* necessidade do acesso;  \n* nível de privilégio;  \n* aderência à função exercida.\n\n### **8.3 Correções**\n\nAcessos considerados inadequados deverão ser removidos ou ajustados imediatamente após a revisão.\n\n## **9\\. Contas Inativas**\n\n### **9.1 Definição**\n\nSerão consideradas inativas as contas sem utilização por período superior a 90 dias consecutivos.\n\n### **9.2 Bloqueio**\n\nContas inativas poderão ser bloqueadas automaticamente pela área de Tecnologia da Informação.\n\n### **9.3 Reativação**\n\nA reativação dependerá de solicitação formal registrada no Helm Service Desk e validação das áreas responsáveis.', 'metadata': {'chunk_id': 'P06_003', 'source': 'P06 – Política de Acesso a Sistemas e Gestão de Credenciais.md', 'document_id': 'P06', 'chunk_number': 3}}

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 56.95s |
| Context Recall | 1.0000 | 25.89s |
| Faithfulness | 1.0000 | 72.38s |
| Answer Relevancy | 0.8034 | 68.80s |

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

Sim. Toda viagem internacional deverá possuir seguro viagem válido durante todo o período da deslocação, e o custo do seguro será assumido pela empresa.

## Contextos recuperados

### Contexto 1

{'document_id': 'P09', 'content': '## **11\\. Viagens Internacionais**\n\n### **11.1 Seguro Viagem**\n\nToda viagem internacional deverá possuir seguro viagem válido durante todo o período da deslocação.\n\nO custo do seguro será assumido pela empresa.\n\n### **11.2 Documentação**\n\nÉ responsabilidade do colaborador garantir a regularidade dos documentos necessários para a viagem.\n\nIncluem-se:\n\n* passaporte;  \n* vistos;  \n* autorizações migratórias;  \n* certificados exigidos pelo país de destino.\n\n### **11.3 Legislação Local**\n\nO colaborador deverá respeitar a legislação vigente no país visitado.\n\n## **12\\. Equipamentos Corporativos**\n\n### **12.1 Utilização**\n\nA utilização de equipamentos corporativos durante viagens deverá seguir a Política de Uso de Equipamentos Corporativos (P07).\n\n### **12.2 Proteção**\n\nOs equipamentos deverão permanecer sob responsabilidade direta do colaborador durante toda a viagem.\n\n## **13\\. Alterações e Cancelamentos**\n\n### **13.1 Comunicação**\n\nAlterações ou cancelamentos deverão ser comunicados imediatamente ao gestor responsável.\n\n### **13.2 Custos**\n\nCustos decorrentes de alterações ou cancelamentos sem justificativa poderão ser analisados individualmente.\n\n## **14\\. Situações de Emergência**\n\nDurante a viagem, o colaborador deverá comunicar imediatamente situações que possam impactar:\n\n* sua segurança;  \n* a continuidade das atividades;  \n* os recursos corporativos;  \n* os compromissos profissionais agendados.', 'metadata': {'source': 'P09 – Política de Viagens Corporativas.md', 'chunk_number': 3, 'document_id': 'P09', 'chunk_id': 'P09_003'}}

### Contexto 2

{'document_id': 'P07', 'content': '## **10\\. Trabalho Remoto e Internacional**\n\n### **10.1 Trabalho Remoto**\n\nOs equipamentos corporativos poderão ser utilizados em regime remoto, observadas as diretrizes previstas nas políticas da empresa.\n\n### **10.2 Trabalho Internacional**\n\nA utilização dos equipamentos corporativos fora do território nacional dependerá de aprovação prévia do gestor responsável e da área de Tecnologia da Informação.\n\n### **10.3 Segurança**\n\nDurante viagens nacionais ou internacionais, o colaborador deverá adotar medidas adicionais de proteção física e lógica dos equipamentos.\n\n## **11\\. Perda, Roubo e Furto**\n\n### **11.1 Comunicação Imediata**\n\nSituações de perda, roubo ou furto deverão ser comunicadas imediatamente à área de Tecnologia da Informação por meio do Helm Service Desk.\n\n### **11.2 Boletim de Ocorrência**\n\nNos casos de roubo ou furto, deverá ser apresentado boletim de ocorrência em até 48 horas após o incidente.\n\n### **11.3 Bloqueio de Acessos**\n\nA empresa poderá bloquear acessos corporativos e adotar medidas de proteção dos dados armazenados no equipamento.', 'metadata': {'chunk_id': 'P07_004', 'chunk_number': 4, 'document_id': 'P07', 'source': 'P07 – Política de Uso de Equipamentos Corporativos.md'}}

### Contexto 3

{'document_id': 'P09', 'content': '# **P09 – Política de Viagens Corporativas**\n\n## **1\\. Objetivo**\n\nEsta política estabelece as diretrizes para planejamento, aprovação, realização e prestação de contas de viagens corporativas realizadas em nome da Helm Tech.\n\nO objetivo é garantir que as viagens ocorram de forma segura, eficiente e alinhada às necessidades do negócio, assegurando o uso responsável dos recursos corporativos.\n\n## **2\\. Escopo**\n\nEsta política aplica-se a todos os colaboradores da Helm Tech autorizados a realizar viagens a trabalho.\n\nAs diretrizes abrangem:\n\n* viagens nacionais;  \n* viagens internacionais;  \n* participação em eventos;  \n* visitas a clientes;  \n* treinamentos externos;  \n* atividades de representação institucional.\n\n## **3\\. Princípios Gerais**\n\nAs viagens corporativas deverão:\n\n* possuir finalidade profissional legítima;  \n* contribuir para os objetivos da empresa;  \n* observar os princípios de economicidade;  \n* respeitar as políticas internas vigentes;  \n* priorizar alternativas financeiramente adequadas.\n\n## **4\\. Planejamento da Viagem**\n\n### **4.1 Antecedência**\n\nAs solicitações de viagem deverão ser realizadas com antecedência mínima de 10 dias úteis.\n\n### **4.2 Exceções**\n\nSituações emergenciais poderão ser avaliadas excepcionalmente pela liderança responsável.\n\n### **4.3 Justificativa**\n\nToda solicitação deverá conter:\n\n* objetivo da viagem;  \n* local de destino;  \n* período previsto;  \n* estimativa de custos;  \n* benefícios esperados para a empresa.', 'metadata': {'source': 'P09 – Política de Viagens Corporativas.md', 'chunk_id': 'P09_000', 'document_id': 'P09', 'chunk_number': 0}}

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | 1.0000 | 65.14s |
| Context Recall | 1.0000 | 21.82s |
| Faithfulness | 0.6667 | 56.79s |
| Answer Relevancy | 0.7445 | 66.37s |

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

