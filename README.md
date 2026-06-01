# Binance Futures Testnet Trading Bot

## Overview

A Python CLI-based trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Features

- BUY and SELL orders
- MARKET and LIMIT order support
- Input validation
- Error handling
- Logging

## Installation

pip install -r requirements.txt

## Setup

Create a .env file:

API_KEY=your_api_key

API_SECRET=your_secret_key

## Run Examples

Market Order:

python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.001

Limit Order:

python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.001 --price 75000

## Assumptions

- Valid Binance Testnet account
- Python 3.x installed