# Fallback local no Windows

Um experimento pequeno para observar o que acontece quando um provedor de texto falha. O programa recebe um arquivo de tarefas e produz uma lista Markdown. Se um comando externo estiver configurado, tenta usá-lo primeiro. Se o comando falhar, exceder o tempo limite ou alterar uma tarefa, uma rotina local produz a lista. O terminal informa qual caminho gerou o arquivo.

## Teste no PowerShell

Extraia a pasta e abra o PowerShell nela. Você precisa de Python 3.9 ou superior, com o comando `py` disponível. Os exemplos usam apenas a biblioteca padrão e funcionam sem internet, chave de API ou assinatura.

```powershell
py -3 executar.py tarefas.txt resultado-local.md
py -3 executar.py tarefas.txt resultado-provedor.md --provedor py -3 provedor_demo.py disponivel
py -3 executar.py tarefas.txt resultado-falha.md --provedor py -3 provedor_demo.py indisponivel
Get-Content -Encoding UTF8 resultado-falha.md
```

As três execuções devem produzir as mesmas três tarefas. A origem indicada no terminal será, respectivamente, `local`, `provedor` e `local`. Para repetir um teste, escolha outro nome de saída. O programa preserva arquivos já existentes.

## Experimento com resposta incorreta

Troque o modo do simulador por `resposta-invalida` e escolha um novo arquivo de saída. A execução do simulador termina com sucesso, mas o conteúdo falha na validação. A rotina local assume e preserva as tarefas.

## Como integrar outro comando

Passe o executável e seus argumentos depois de `--provedor`, sempre no fim da linha. O processo recebe em sua entrada padrão um objeto JSON UTF-8 com as chaves `tarefa` e `texto`. Ele deve escrever somente o Markdown em UTF-8 na saída padrão. O tempo limite padrão é 10 segundos. Para mudá-lo, coloque, por exemplo, `--timeout 30` antes de `--provedor`.

O exemplo fornecido simula o provedor no próprio computador. Para usar um modelo real, é preciso fornecer um adaptador que entenda esse contrato. O adaptador recebe o texto integral da entrada. Para esta tarefa, a validação exige uma linha por item, na ordem original, com prefixo de lista. Outras tarefas exigem critérios de validação próprios.
