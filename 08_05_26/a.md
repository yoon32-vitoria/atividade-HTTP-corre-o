## Etapa 1: Mapeamento Completo

### Escolha:

- 3 códigos da família 3xx
 
- 4 códigos da família 4xx

- 4 códigos da família 5xx

### Para cada código, informe:

- Nome do status (ex: 404 Not Found)

- Descrição técnica resumida

## Etapa 2: Investigação Técnica (nível raiz)

### Para cada erro, responda:

O problema é:

- ( ) Cliente

- ( ) Servidor

- ( ) Infraestrutura / rede

- Em que camada ele ocorre?

- Front-end, Back-end, Banco de Dados, API externa, Servidor web

- Qual foi a sequência provável de eventos que levou ao erro? (explique como se estivesse investigando logs reais)

### Família 3XX:

### 302:

- nome: Found
- Descrição técnica: Significa que o a rota do que foi solicitado foi alterada temporariamente.
- O problema é: Servidor.
- sequência provável de eventos: Basta o cliente acessar um recurso que teve sua rota alterada.
- Em que camada ele ocorre: Back-end.

### 300:

- nome: Multiples choices
- Descrição técnica:Quando ela fornece mais de uma resposta possível, mas as respostas podem ser processadas de jeitos diferentes.
- O problema é: Servidor
- sequência provável de eventos:  O cliente faz uma requisição e o servidor responde com uma lista de respostas.
- Em que camada ele ocorre:Back-end.

### 303:

- nome: See other
- Descrição técnica :O servidor envia isso para que o cliente obtenha o que foi solicitado por outra URI, por uma solicitação GET.
- O problema é: Servidor
- sequência provável de eventos: O cliente faz a requisição e o servidor envia uma página de confirmação.
- Em que camada ele ocorre:Back-end.

## Família 4XX:

### 400:

- nome: Bad Request
- Descrição técnica: O servidor não pode ou não irá processar a solicitação devido ao erro do próprio cliente.
- O problema é:Cliente
- sequência provável de eventos:O cliente enviar a requisição com um corpo mal formado.
- Em que camada ele ocorre:Back-end.

### 401:

- nome: Unauthorized
- Descrição técnica: Significa que o cliente não foi autenticado no servidor.
- O problema é:Cliente
- sequência provável de eventos:O cliente enviar uma requisição sem token(autenticação).
- Em que camada ele ocorre:Back-end.

### 404:

- nome: Not Found
- Descrição técnica: Significa que o servidor não foi reconhecido ou não foi encontrado, ou que o próprio recurso não existe mais.
- O problema é:Cliente
- sequência provável de eventos:O cliente tentou acessar uma coisa que não existe.
- Em que camada ele ocorre:Back-end.

### 405:

- nome: Method Not Allowed
- Descrição técnica: A solicitação do cliente é válida mas a rota que foi mandada está errada .
- O problema é:Cliente.
- sequência provável de eventos:Cliente manda requisição para uma rota que não aceita esse tipo de requisição.
- Em que camada ele ocorre:Back-end.

## Família 5XX:

## 503:

- nome: Service Unavailable
- Descrição técnica: O servidor não está pronto para receber solicitações e pode estar em manutenção ou sobrecarregado.
- O problema é:Servidor.
- sequência provável de eventos:O servidor não está pronto para atender a requisição.
- Em que camada ele ocorre:Servidor web.
## 500:

- nome: Internal Server Error
- Descrição técnica: O servidor encontrou uma situação em que ele não sabe lidar.
- O problema é:Servidor.
- sequência provável de eventos:Servidor encontra condição inesperada que impede que a requisição seja atendida.
- Em que camada ele ocorre:Back-end.

## 510:

- nome: Not Extended
- Descrição técnica: Extensões adicionais á solicitação são necessárias para que o servidor atenda.
- O problema é:Cliente.
- sequência provável de eventos:O cliente manda uma requisição que não é suportada pelo servidor.
- Em que camada ele ocorre:Back-end

## 505:

- nome: HTTP Version Not Suported
- Descrição técnica: A versão usada do HTTP não suporta o servidor.
- O problema é:Cliente.
- sequência provável de eventos:O servidor não suporta a verssão do HTTP.
- Em que camada ele ocorre:Servidor Web.


