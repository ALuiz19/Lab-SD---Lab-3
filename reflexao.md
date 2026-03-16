# Bloco de Reflexão — Lab 05

## 1) Stubs e skeletons
Na Tarefa 2, deu para ver que o `stub` e o `skeleton` funcionam como uma ponte. O `stub` fica no lado do cliente, na função `_stub_chamar`, e cuida de transformar os dados em JSON para enviar pelo socket. Já o `skeleton` fica no servidor, em `_skeleton_tratar_conexao`, recebe esses bytes, faz o "dispatch" para a função certa e devolve a resposta. Sem eles, a gente teria que escrever código de rede manual para cada função do sistema, o que seria um pesadelo para dar manutenção e aumentaria muito o risco de erro.

## 2) REST não é RPC
A diferença que mais saltou aos olhos entre a Tarefa 1 e a 3 foi o foco da modelagem. No XML-RPC, eu estava focado em "chamar uma ação", como se o servidor fosse uma extensão do meu código local (`proxy.calcular`). Já no REST, a lógica muda para "manipular um recurso" usando URIs, como `/produtos`. Isso segue a ideia do Fielding de interface uniforme: em vez de inventar nomes de funções, a gente usa os verbos padrão do HTTP (GET, POST, etc.) para mexer no estado dos recursos.

## 3) Evolução de contrato
No gRPC (Tarefa 4), o arquivo `.proto` é o que garante a segurança do contrato. Se eu precisar colocar um campo novo de `unidade` na resposta, os clientes que já existem não quebram, porque o Protobuf ignora o que não conhece e foca nos números de campo que já estavam definidos. No REST, como o JSON é mais "solto" e não tem um schema formal obrigatório, a gente até consegue evoluir, mas fica muito mais dependente de convenções e validações manuais, o que facilita o aparecimento de erros silenciosos.

## 4) Escolha de tecnologia
Para parceiros externos, eu recomendaria REST com JSON, porque é o padrão de mercado, fácil de testar com ferramentas tipo Postman e tem uma curva de aprendizado menor. Agora, para a comunicação interna entre os 10 microsserviços, o gRPC é muito melhor: o contrato forte do `.proto` evita que um time quebre o código do outro e a serialização binária é bem mais eficiente para o tráfego interno, baixando a latência.

## 5) Conexão com Lab 04
O perigo da transparência do RPC é que ela pode "enganar" o desenvolvedor. Como a chamada parece uma função comum do Python, a gente acaba esquecendo que tem uma rede no meio que pode oscilar ou falhar. Isso pode levar a decisões ruins, tipo colocar uma chamada remota dentro de um loop muito pesado sem considerar timeouts ou retentativas. Como vimos no Lab 04, a transparência é legal, mas temos que tratar as chamadas remotas sabendo que elas se comportam de um jeito bem diferente das locais.