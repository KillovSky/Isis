# Parâmetros utilizáveis

Gerado a partir do catálogo `endpoints.json`, conferido com o plugin `iris/terminal` da Iris 2.1.0.

## 1. Dados de cada mensagem (`env`)

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | string | ID da mensagem. |
| `chatId` | string | ID da conversa. |
| `chatName` | string | Nome do grupo (ou o próprio ID). |
| `isGroup` | bool | É grupo? |
| `senderId` | string | ID do autor. |
| `senderName` | string | Nome exibido do autor. |
| `body` | string | Texto ou legenda. |
| `mediaType` | string | text, image, video, audio, sticker, document… |
| `timestamp` | number | Momento informado pela Iris. |
| `fromMe` | bool | Enviada pelo bot (ignorada pelos parceiros, para evitar loops). |
| `hasMedia` | bool | Há mídia para baixar (visualização única: false). |
| `mediaMime` | string? | Mimetype da mídia. |
| `mediaFilename` | string? | Nome do documento. |
| `quotedMsg` | objeto? | {id,senderId,senderName,body,mediaType} da mensagem respondida. |
| `mentions` | string[]? | IDs mencionados. |
| `key` | objeto | {remoteJid,id,fromMe}; use em quotedMsgKey. |
| `isCmd` | bool | Começa com um prefixo configurado. (calculado pelo parceiro) |
| `prefix` | string | Prefixo usado. (parceiro) |
| `command` | string | Comando em minúsculas, sem prefixo. (parceiro) |
| `args` | lista | Argumentos separados por espaço. (parceiro) |
| `arg` | string | Tudo após o comando, preservando quebras de linha. (parceiro) |
| `isOwner` | bool | senderId está em commands.owners. (parceiro) |

Campos da Íris antiga (`reply`, `printerMessage`, `startlog`) não existem mais: use `key` para citar.

## 2. Ações (`api(ação, parâmetros)`)

Permissão **admin** exige `permissions.admin: true`; **exec** exige `permissions.exec: true`.

### Mensagens

| Ação | Rota | Obrigatórios | Opcionais | Permissão | O que faz |
|---|---|---|---|---|---|
| `send` | POST `/api/dashboard/send` | `chatId` `text` | `mentions` `quotedMsgKey` `quotedBody` `quotedMediaType` `senderParticipant` | - | Envia texto, com menções e resposta citando outra mensagem. |
| `sendMedia` | POST `/api/dashboard/send-media` | `chatId` `mediaBase64` `mimetype` | `caption` `filename` `asSticker` `asGif` `ptt` `quotedMsgKey` | - | Envia imagem, vídeo, áudio, documento ou figurinha. |
| `sendToNumber` | POST `/api/dashboard/send-to-any` | `number` `text` | - | - | Envia texto a um número sem conversa prévia. |
| `react` | POST `/api/dashboard/react` | `chatId` `msgId` `emoji` | `remoteJid` `fromMe` `senderId` `body` | - | Reage a uma mensagem (emoji vazio remove). |
| `edit` | POST `/api/dashboard/edit-message` | `chatId` `msgId` `newText` | `remoteJid` | - | Edita uma mensagem enviada pelo bot. |
| `delete` | POST `/api/dashboard/delete-message` | `chatId` `msgId` | `remoteJid` `fromMe` | admin | Apaga uma mensagem para todos. |
| `pin` | POST `/api/dashboard/pin-message` | `chatId` `msgId` | `remoteJid` `fromMe` `duration` | - | Fixa uma mensagem (duration em segundos, padrão 86400). |
| `forward` | POST `/api/dashboard/forward` | `toChatId` `fromChatId` `msgId` | - | - | Limitado na Iris atual: envia só um aviso de encaminhamento, não o conteúdo original. |
| `presence` | POST `/api/dashboard/presence` | `chatId` | `presence` | - | composing, recording, available, paused ou unavailable. |
| `presenceSubscribe` | POST `/api/dashboard/presence-subscribe` | `chatId` | - | - | Assina a presença de um contato. |
| `markRead` | POST `/api/dashboard/read` | `chatId` | - | - | Limitado na Iris atual: apenas envia presença "available". |
| `history` | POST `/api/dashboard/history` | `chatId` `oldestId` | `fromMe` `timestamp` `count` | - | Pede ao WhatsApp mensagens mais antigas (count de 1 a 100). |
| `rejectCall` | POST `/api/dashboard/reject-call` | `callId` `callFrom` | - | - | Rejeita uma chamada. |
| `label` | POST `/api/dashboard/label` | `chatId` `labelId` | `messageId` `remove` | - | Etiquetas (somente WhatsApp Business). |

### Grupos

| Ação | Rota | Obrigatórios | Opcionais | Permissão | O que faz |
|---|---|---|---|---|---|
| `groups` | GET `/api/dashboard/groups` | - | - | - | Lista os grupos e os recursos ligados em cada um. |
| `group` | GET `/api/dashboard/groups/{chatId}` | `chatId` | - | - | Detalhes, membros, prefixo e idioma do grupo. |
| `participants` | GET `/api/dashboard/group-participants` | `chatId` | - | - | Participantes em tempo real. |
| `groupUpdate` | PATCH `/api/dashboard/groups/{chatId}` | `chatId` | `feature` `enabled` `ignore_group` `lang` `prefix` | admin | Altera um item por chamada. feature: leveling, welcome, farewell, antilink, antispam, muteall. |
| `groupSettings` | POST `/api/dashboard/group-settings` | `chatId` | `subject` `desc` `restrict` | admin | Nome, descrição e restrição. A Iris responde ok mesmo se o WhatsApp recusar. |
| `promote` | POST `/api/dashboard/member/promote` | `chatId` `userId` | - | admin | Promove a administrador. |
| `demote` | POST `/api/dashboard/member/demote` | `chatId` `userId` | - | admin | Remove o cargo de administrador. |
| `remove` | POST `/api/dashboard/member/remove` | `chatId` `userId` | - | admin | Remove o membro do grupo. |
| `inviteLink` | GET `/api/dashboard/group-invite` | `chatId` | - | admin | Obtém o link de convite. |
| `inviteReset` | POST `/api/dashboard/group-invite-reset` | `chatId` | - | admin | Revoga e gera um novo link. |
| `disappearing` | POST `/api/dashboard/disappearing` | `chatId` | `duration` | admin | Mensagens temporárias: 0, 86400, 604800 ou 7776000. |

### Canais, comunidades e usuários

| Ação | Rota | Obrigatórios | Opcionais | Permissão | O que faz |
|---|---|---|---|---|---|
| `channelCreate` | POST `/api/dashboard/channels/create` | `name` | `description` | admin | Cria um canal. |
| `channelFollow` | POST `/api/dashboard/channels/follow` | `jid` | `unfollow` | - | Segue ou deixa de seguir um canal. |
| `communityCreate` | POST `/api/dashboard/communities/create` | `subject` | `body` | admin | Cria uma comunidade. |
| `profile` | GET `/api/dashboard/profile/{userId}` | `userId` | - | - | Perfil: economia, nível por grupo e dados pessoais. |
| `block` | POST `/api/dashboard/block` | `userId` | `block` | admin | Marca/desmarca ban no banco da Iris (não bloqueia o contato no WhatsApp). |

### Consulta e sistema

| Ação | Rota | Obrigatórios | Opcionais | Permissão | O que faz |
|---|---|---|---|---|---|
| `messages` | GET `/api/dashboard/messages` | - | `chatId` `limit` | - | Buffer de mensagens recentes (máx. 200). |
| `lastMessages` | GET `/api/dashboard/last-messages` | - | - | - | Última mensagem de cada conversa. |
| `media` | GET `/api/dashboard/media` | `chatId` `id` | - | - | Baixa a mídia de uma mensagem recente. Resposta binária. |
| `health` | GET `/health` | - | - | - | Verifica se a Iris está no ar. |
| `myIp` | GET `/api/my-ip` | - | - | - | IP do parceiro como a Iris o enxerga. |
| `logout` | POST `/logout` | - | - | - | Encerra a sessão atual. A próxima ação faz login de novo. |
| `stats` | GET `/api/stats` | - | - | - | Uptime, memória e versão do Node. |
| `shellInfo` | GET `/api/shell-info` | - | - | - | Shell e plataforma do servidor. |
| `logs` | GET `/api/logs` | - | - | - | Últimas 500 linhas de log. |

### Administração (cuidado)

| Ação | Rota | Obrigatórios | Opcionais | Permissão | O que faz |
|---|---|---|---|---|---|
| `terminalConfig` | GET `/api/config` | - | - | admin | Configuração do terminal, sem segredos. |
| `terminalConfigSet` | PUT `/api/config` | - | - | admin | Altera a configuração do terminal em memória. Campos livres. |
| `irisConfig` | GET `/api/iris-config` | - | - | admin | Lê o config.json da Iris, sem secretKey. |
| `irisConfigSet` | PUT `/api/iris-config` | - | - | admin | Grava no config.json da Iris. Campos livres. |
| `ips` | GET `/api/ips` | - | - | admin | IPs com tentativas de login. |
| `ipsClear` | DELETE `/api/ips` | - | - | admin | Desbloqueia todos os IPs. |
| `ipUnblock` | DELETE `/api/ips/{ip}` | `ip` | - | admin | Desbloqueia um IP. |
| `exec` | POST `/exec` | `command` | `cwd` `timeoutMs` `mode` `replBin` | exec | Executa comando no servidor da Iris. mode: shell, node ou repl. |

## 3. Dicionário de parâmetros

| Nome | Tipo | Significado |
|---|---|---|
| `chatId` | string | ID da conversa (…@g.us, …@s.whatsapp.net ou …@lid). |
| `text` | string | Texto da mensagem. |
| `mentions` | string[] | IDs mencionados. Inclua também @numero no texto. |
| `quotedMsgKey` | objeto | {remoteJid,id,fromMe}; é o campo `key` do evento. |
| `quotedBody` | string | Texto exibido na citação. |
| `quotedMediaType` | string | Tipo da mensagem citada. |
| `senderParticipant` | string | Autor citado, em grupos (`senderId`). |
| `mediaBase64` | string | Arquivo em Base64, sem prefixo data:. |
| `mimetype` | string | Ex.: image/png, audio/ogg; codecs=opus. |
| `caption` | string | Legenda. |
| `filename` | string | Nome do documento. |
| `asSticker` | bool | Enviar como figurinha. |
| `asGif` | bool | Enviar vídeo como GIF. |
| `ptt` | bool | Enviar áudio como mensagem de voz. |
| `number` | string | Somente dígitos, com DDI e DDD. |
| `msgId` | string | Campo `id` do evento. |
| `emoji` | string | Um emoji. |
| `remoteJid` | string | `key.remoteJid`. |
| `fromMe` | bool | Se a mensagem-alvo é do próprio bot. |
| `senderId` | string | Autor da mensagem-alvo; necessário em grupos. |
| `body` | string | Texto auxiliar (ou descrição da comunidade). |
| `newText` | string | Novo texto. |
| `duration` | number | Duração em segundos. |
| `toChatId` | string | Destino. |
| `fromChatId` | string | Origem. |
| `presence` | string | Estado de presença. |
| `oldestId` | string | ID da mensagem mais antiga conhecida. |
| `timestamp` | number | Unix em segundos. |
| `count` | number | Quantidade (1 a 100). |
| `callId` | string | ID da chamada. |
| `callFrom` | string | ID de quem ligou. |
| `labelId` | string | ID da etiqueta. |
| `messageId` | string | Aplica a etiqueta a uma mensagem. |
| `remove` | bool | Remove a etiqueta. |
| `feature` | string | Recurso a ligar/desligar. |
| `enabled` | bool | Usado junto de `feature`. |
| `ignore_group` | bool | Ignorar o grupo. |
| `lang` | string | Ex.: pt-BR. |
| `prefix` | string | Prefixo do grupo. |
| `subject` | string | Nome. |
| `desc` | string | Descrição do grupo. |
| `restrict` | bool | Só admins editam dados do grupo. |
| `userId` | string | ID do usuário. |
| `name` | string | Nome do canal. |
| `description` | string | Descrição do canal. |
| `jid` | string | ID do canal (…@newsletter). |
| `unfollow` | bool | Deixar de seguir. |
| `block` | bool | Padrão true; false desfaz. |
| `limit` | number | Máximo de itens. |
| `id` | string | ID da mensagem com mídia. |
| `command` | string | Comando a executar. |
| `cwd` | string | Diretório de trabalho. |
| `timeoutMs` | number | Tempo limite. |
| `mode` | string | shell, node ou repl. |
| `replBin` | string | Binário do REPL. |
| `ip` | string | IP a desbloquear. |

## 4. Configuração (`config.json`)

| Chave | Padrão | Descrição |
|---|---|---|
| `iris.url` | `http://127.0.0.1:3000` | Endereço do terminal. HTTPS usa a porta 3443. |
| `iris.username` | `User` | `yourName` da Iris (ou `operatorUser`). |
| `iris.password` | vazio | `secretKey` da Iris (ou `operatorPass`). Prefira a variável `IRIS_PASSWORD`. |
| `iris.verifyTls` | `true` | Use `false` só com certificado autoassinado local. |
| `commands.prefixes` | `["!","/"]` | Prefixos reconhecidos. |
| `commands.owners` | `[]` | Números ou IDs com acesso aos comandos de dono. |
| `commands.unknownReply` | `false` | Responder a comandos desconhecidos. Deixe `false`: outros comandos pertencem à Iris. |
| `commands.fromMe` | `false` | Atende comandos enviados pelo próprio número da Iris. Leia `PROTOCOLO.md` antes de ligar. |
| `permissions.admin` | `false` | Libera ações que alteram grupos, contas ou configuração. |
| `permissions.exec` | `false` | Libera `/exec` (shell no servidor da Iris). |
| `permissions.eval` | `false` | Libera avaliar código na máquina do parceiro. |
| `updates.intervalSeconds` | `3600` | Intervalo da checagem de versão; `0` desliga. |

Variáveis de ambiente `IRIS_URL`, `IRIS_USERNAME` e `IRIS_PASSWORD` têm prioridade sobre o arquivo.
