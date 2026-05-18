# Simple site parser 

Site parser for simple html sites using telegram notification about changes

## Requirements

- Python 3.14+
- See `requirements.txt`

## Quick Start

1. Install dependencies:

```bash
pip install -r requirements.txt
```
2. Setup .env file:
```bash
TOKEN=token_for_bot
URL=the_url_you_want_to_parse
```
3. Run the parser:
```bash
python main.py
```
Then, in your bot:
* Send /start to see all allowed commands.
* Send /link to start receiving notifications (works only with 1 user).