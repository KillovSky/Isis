# Ísis

Plugin em Python para a [Iris](https://github.com/KillovSky/Iris) 2.0. Roda em um processo separado e usa os recursos da Iris pela rede: recebe as mensagens por Socket.IO e age pela API REST. Não é preciso alterar o código da Iris.

## Requisitos

- Python 3.10 ou superior.
- Iris 2.0 em execução, com o plugin `iris/terminal` ativo (porta HTTP 3000 por padrão).

## Instalação

1. Em `settings/config.json`, preencha `commands.owners` com o seu número (DDI e DDD, só dígitos).
2. Informe a senha da Iris (`secretKey`) pela variável `IRIS_PASSWORD`. Se o usuário não for `User`, defina também `IRIS_USERNAME`.
3. Instale e execute:

```bash
export IRIS_PASSWORD='sua-senha'
pip install -r requirements.txt
python start.py
```

Envie `!pyping` em um chat para testar.

## Comandos

| Comando | O que faz |
|---|---|
| `!pymenu` | Lista os comandos |
| `!pyping` | Reage e responde |
| `!pyenv` | Mostra os dados da mensagem |
| `!pygrupo` | Resumo do grupo |
| `!pyapi <ação> {json}` | Qualquer ação do catálogo (dono) |
| `!evalpy <código>` | Executa código (dono, `permissions.eval`) |

Os comandos de dono exigem que o remetente esteja em `commands.owners`. Em grupos que usam LID, cadastre o número do LID (veja `senderId` em `!pyenv`).

## Criando um comando

```python
# isis/commands/general.py
@command("ola")
def hello(client: IrisClient, message: Message) -> None:
    client.reply(message, f"Olá, {message.data['senderName']}!")
```

Qualquer recurso da Iris é uma chamada do catálogo:

```python
client.api("presence", {"chatId": message.chat_id, "presence": "composing"})
```

As ações, os campos de cada mensagem e as opções de configuração estão em [docs/PARAMETROS.md](docs/PARAMETROS.md). O funcionamento da conexão está em [docs/PROTOCOLO.md](docs/PROTOCOLO.md).

## Segurança

- Ações que alteram grupos, contas ou configuração ficam bloqueadas até `permissions.admin`.
- `permissions.exec` libera um shell **no servidor da Iris**; `permissions.eval` libera a execução de código na máquina do plugin. Ligue somente se precisar.
- Fora de `localhost`, use HTTPS.

## Estrutura

```
start.py             ponto de entrada
isis/app.py          ciclo de vida e fila de mensagens
isis/config.py       configuração
isis/iris/           cliente REST, eventos Socket.IO e mensagem
isis/commands/       registro e comandos
settings/            configuração e catálogo de ações
docs/                referência
```

## Licença

MIT. Veja [LICENSE](LICENSE).
