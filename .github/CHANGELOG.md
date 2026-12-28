### v2.0.0

- `config.json` salvo com BOM por editores do Windows passa a ser aceito.

Compatibilidade com a Iris 2.0. A versão anterior não conecta nela.

#### Mudanças incompatíveis
- Conexão por login e sessão, com eventos via Socket.IO e ações pela API REST. `/messages` e `/send` deixam de ser usados.
- `config.json` mudou de formato e agora fica em `settings/`.
- Os campos `reply`, `printerMessage` e `startlog` não existem mais; para citar, use `key`.
- Removidos: o carregador dinâmico (`indexer`, `symlinks.json`), as funções `kill` e `fallback` e a dependência `aiohttp`.
- Comandos de exemplo ganharam o prefixo `py` para que vários parceiros convivam no mesmo chat.

#### Novidades
- Catálogo com todas as ações da Iris (`settings/endpoints.json`) e permissões `admin`, `exec` e `eval`.
- Reconexão com espera exponencial; login recusado encerra o processo para não bloquear o IP.
- Mensagens do próprio bot são ignoradas, evitando laços de resposta.
- Código reorganizado por responsabilidade e documentação em `docs/`.

### v1.0.0

- **Lançamento Inicial**: Primeira versão BETA disponível do Projeto Ísis.
- **Notas Importantes**: Esta é uma versão global BETA. Em breve, a documentação detalhada será movida para uma Wiki dedicada.
- **Funcionalidade**: Esta versão oferece uma base inicial. Funcionalidades avançadas, mais idiomas, melhorias e personalizações adicionais serão incluídas em futuras atualizações.

## Detalhes

1. **Lançamento**
   - Primeira versão de lançamento! Inclui apenas os recursos essenciais para começar a integração do Python com o Projeto Íris.

2. **Documentação e Suporte**
   - A documentação completa será transferida para uma Wiki própria da Ísis em breve. Acompanhe as atualizações na GitHub e nas redes sociais para acessar informações mais detalhadas e exemplos de uso.