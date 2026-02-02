# Forex Bot (XAUUSD London Breakout)

## Overview

This is an automated trading bot for XAUUSD (Gold) using the London Breakout strategy. The project combines a Python backend for trading logic with a React/TypeScript frontend for potential dashboard visualization. The bot monitors market data, identifies trading opportunities during the London session, and sends trading signals via Telegram.

**Core Features:**
- London Breakout strategy implementation for XAUUSD
- Asian session range detection (00:00-06:00 London time)
- Breakout signal generation with ATR-based stop loss and take profit
- High-impact news filtering to avoid volatile periods
- Telegram notifications for trading signals
- SQLite persistence for bot state and daily trade counting

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Dual-Runtime Architecture
The project uses a hybrid approach with Node.js spawning a Python process:
- **Node.js (server/index.ts)**: Entry point that spawns the Python FastAPI application
- **Python (app/)**: Core trading logic using FastAPI, APScheduler, and async operations

### Backend Components (Python)

**API Layer (FastAPI)**
- `app/main.py`: FastAPI application with health check and status endpoints
- Endpoints: `/health` (liveness), `/status` (trading state)

**Scheduler (APScheduler)**
- `app/scheduler.py`: Async scheduler running trading cycles on intervals
- Handles market data fetching, strategy execution, and signal generation

**Strategy Layer**
- `app/strategy/london_breakout.py`: Core breakout logic with Asian range detection
- `app/strategy/indicators.py`: Technical indicators (EMA, ATR calculations)
- `app/strategy/filters.py`: Trade filters (news events, daily limits, time windows)

**Data Providers**
- `app/providers/alternative_provider.py`: TwelveData API integration for market data
- `app/providers/manual_calendar.py`: JSON-based economic calendar for news filtering
- `app/providers/oanda.py`: Alternative OANDA provider (available but not primary)
- Abstract base classes define provider interfaces

**State Management**
- `app/state/storage.py`: SQLite-based key-value store for persistence
- Tracks: market status, daily trade count, last signal, Asian range, open trades

**Notifications**
- `app/telegram/bot.py`: Async Telegram bot for sending trading signals

### Frontend Components (React/TypeScript)

**Framework**: React with Vite, TypeScript, and TailwindCSS
- Uses shadcn/ui component library (Radix UI primitives)
- React Query for data fetching
- Wouter for routing

**Current State**: Frontend scaffolding is in place but no trading dashboard pages are implemented yet. The UI components are ready for building monitoring interfaces.

### Database Architecture

**Python State (SQLite)**
- Location: `data/bot_state.db`
- Simple key-value store pattern for trading state

**Node.js Schema (PostgreSQL via Drizzle)**
- `shared/schema.ts`: Defines user authentication tables
- Currently minimal - just users table for potential auth features
- Uses Drizzle ORM with PostgreSQL dialect

### Configuration

Environment variables managed through:
- `app/config.py`: Pydantic settings for Python components
- Required secrets: `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `TWELVEDATA_API_KEY`
- Optional: `NEWS_PROVIDER`, `MANUAL_CALENDAR_PATH`

### Trading Strategy Parameters

- **Pair**: XAU/USD
- **Timeframe**: 15-minute candles
- **Asian Range**: 00:00-06:00 London time
- **Breakout Threshold**: Close outside range + 0.15 × ATR
- **Risk Management**: SL = 1.0 × ATR, TP = 2.0 × ATR
- **Daily Limit**: 1 trade per day

## External Dependencies

### Market Data
- **TwelveData API**: Primary source for XAUUSD price data and candles
- Requires API key in `TWELVEDATA_API_KEY` environment variable

### Notifications
- **Telegram Bot API**: Sends trading signals and system status messages
- Requires `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`

### Economic Calendar
- **Manual JSON file**: `data/calendar.json` for high-impact USD news events
- Used to filter trades around volatile periods (±30 minute buffer)

### Database
- **SQLite**: Python bot state persistence (no external service needed)
- **PostgreSQL**: Configured via Drizzle for Node.js features (requires `DATABASE_URL`)

### Python Dependencies
- FastAPI, Uvicorn (web framework)
- APScheduler (task scheduling)
- python-telegram-bot (notifications)
- requests, pytz (HTTP, timezone handling)
- pydantic-settings (configuration)

### Node.js Dependencies
- Express 5.x (HTTP server)
- Drizzle ORM with PostgreSQL driver
- React 18, Vite, TailwindCSS (frontend)
- shadcn/ui components (Radix UI based)