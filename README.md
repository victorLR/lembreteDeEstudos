# Lembrete de Estudos

Aplicativo simples para exibir apenas as tarefas agendadas para o dia atual.

## Como funciona

- O aplicativo procura por `schedule.json` no mesmo diretório. Se existir uma chave `"YYYY-MM-DD"` para a data atual, ele mostrará apenas os itens dessa data.
- Ao remover um item agendado para hoje, a remoção é registrada em `state.json` (assim a agenda original permanece). Ao adicionar itens durante o dia, eles também são salvos em `state.json` e valem apenas para o dia.
- Se não houver entrada para o dia em `schedule.json`, o aplicativo usa `tasks.txt` (modo antigo).

## Arquivos principais

- `lembrete.py` — aplicativo GUI que mostra o lembrete do dia.
- `schedule.json` — agenda diária (formato: `{ "YYYY-MM-DD": ["tarefa1", "tarefa2"] }`).
- `state.json` — armazena remoções e adições feitas pelo usuário por data (mantido automaticamente).
- `tasks.txt` — fallback para quando não houver agenda para a data atual.
- `setup_startup.py` — cria um atalho na pasta de Inicializar do Windows para abrir o lembrete ao ligar o PC.

## Testar localmente

```powershell
python lembrete.py
```

## Ativar inicialização automática

```powershell
python setup_startup.py
```

## Expandir a agenda

- Edite `schedule.json` e adicione chaves com o formato `"YYYY-MM-DD": ["item1", "item2"]` para cada dia que quiser agendar.
- Eu já criei a primeira semana (22/05/2026 → 30/05/2026) como exemplo em `schedule.json`.
- Se quiser, eu posso gerar automaticamente todo o cronograma que você me enviou e popular `schedule.json` com todas as datas até 31/12/2026.

## Observações

- `state.json` é atualizado automaticamente pelo aplicativo; não edite manualmente a não ser que saiba o que está fazendo.
- O botão "Remover selecionado" marca a tarefa como concluída para o dia e evita que ela reapareça quando houver uma agenda para a mesma data.

## Widget — uso rápido

- Execute `python lembrete.py` para abrir o widget compacto.
- O widget abre em modo compacto mostrando a tarefa principal do dia; clique no botão de menu (☰) para expandir.
- Arraste o widget segurando o cabeçalho para mover pela tela.
- No modo expandido: duplo-clique em uma tarefa para removê-la (confirmação é exibida).
- Para adicionar uma tarefa somente para o dia atual, digite no campo e clique em `Adicionar (hoje)`.
- Fechar com o botão ✕ encerra o widget; o arquivo `state.json` mantém remoções/adicionos por data.

Se quiser que eu gere automaticamente o `schedule.json` com todas as datas até 31/12/2026 com base no cronograma que você enviou, eu faço isso em seguida.
