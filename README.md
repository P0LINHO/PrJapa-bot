# PrJapa bot

Instruções rápidas para rodar o bot localmente.

1. Crie um ambiente virtual (opcional, recomendado):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instale dependências:

```powershell
py -3 -m pip install -U -r requirements.txt
```

3. Copie o exemplo de `.env` e adicione seu token:

```powershell
copy .env.example .env
# edite .env e coloque DISCORD_TOKEN=seu_token_aqui
```

4. Rode o bot:

```powershell
py -3 test\main.py
```

Segurança: nunca compartilhe seu token e não comite o arquivo `.env`.
