# Forex Bot (XAUUSD London Breakout)

Este é um bot de trading automatizado desenvolvido em Python 3.11+ para operar XAUUSD utilizando a estratégia London Breakout.

## Estrutura do Projeto

- **app/main.py**: Ponto de entrada FastAPI (Health/Status).
- **app/scheduler.py**: Agendador de tarefas (APScheduler) que roda o ciclo de trading.
- **app/strategy/**: Lógica de trading (London Breakout, Indicadores, Filtros).
- **app/providers/**: Integrações com TwelveData e Calendário Manual.
- **app/telegram/**: Bot de notificação.
- **data/**: Armazenamento SQLite persistente.

## Configuração

Configure as seguintes variáveis de ambiente (Secrets no Replit):

- `TELEGRAM_BOT_TOKEN`: Token do seu bot no Telegram.
- `TELEGRAM_CHAT_ID`: ID do chat para receber sinais.
- `TWELVEDATA_API_KEY`: API Key da TwelveData.
- `NEWS_PROVIDER`: "manual" (default).
- `MANUAL_CALENDAR_PATH`: Caminho para o JSON de notícias (default: `/data/calendar.json`).

## Como Rodar

Execute o seguinte comando no Shell:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Estratégia

- **Par**: XAUUSD
- **Timeframe**: 15m (com filtro de tendência).
- **Asian Range**: 00:00 - 06:00 (Horário de Londres).
- **Breakout**: Fechamento do candle 15m fora do range + 0.15 * ATR.
- **Gestão de Risco**: SL = 1.0 * ATR, TP = 2.0 * ATR.
- **Filtros**:
  - Janela de horário.
  - Notícias de alto impacto (USD) +/- 30min.
  - Limite de 1 trade por dia.
  - Filtro de tendência (EMA).

## Avisos de Risco

O trading de divisas e commodities envolve risco substancial e não é adequado para todos os investidores. O alto grau de alavancagem pode trabalhar contra você, bem como a seu favor. O desempenho passado não é indicativo de resultados futuros. Utilize este software por sua conta e risco. O autor não se responsabiliza por perdas financeiras.

## Status do Sistema

- `/health`: Verifica se o serviço está online.
- `/status`: Retorna o estado atual do bot (último sinal, range, contagem diária).
