# Documentação da API — BIScan

## Base URL

```text
http://127.0.0.1:5000
```

A API utiliza JSON nas respostas e `multipart/form-data` no envio da imagem.

## Endpoint

### Extrair dados do documento

```http
POST /api/v1/
```

### Corpo da requisição

Envie a imagem no campo `image`:

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---:|---|
| `image` | arquivo | Sim | Imagem contendo o código legível do Bilhete de Identidade |

Formatos comuns suportados pelo Pillow podem ser enviados, como JPG e PNG.


## Resposta de sucesso

Se o arquivo for recebido e os dados forem processados, a API retorna:

```json
{
  "data": {
    "data_nascimento": "DD/MM/AAAA",
    "nif": "0000000000000000",
    "nome": "RICARDO CAYOCA",
    "validade": "DD/MM/AAAA"
  },
  "msg": "Dados extraidos com sucesso!",
  "status": true
}
```


## Resposta sem arquivo

Quando o campo `image` não é enviado:

```json
{
  "data": {},
  "msg": "Não foi possível encontrar os dados. verifique a qualidade e o QRcode e o parameto 'image'",
  "status": false
}
```

## Observações

- Códigos HTTP: `200` dados lidos; `400` sem ficheiro; `413` ficheiro maior que 10 MB; `422` não foi possível ler o QR; `500` erro no servidor.
- A extração depende da qualidade da imagem e da legibilidade do código.
- Para obter todos os dados esperados, o conteúdo decodificado deve seguir o formato reconhecido pelo serviço.
