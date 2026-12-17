# Ecos de Eldoria

Jogo de aventura cooperativo online para dois jogadores, direto no navegador.
Servidor em Python (FastAPI + Socket.IO) e jogo em JavaScript (Phaser 3 a partir da Etapa 2).

**Estado atual: Etapa 1.** Tela inicial, como jogar, configurações (volume), música ambiente,
salas online com código e link, escolha de personagem, "pronto" e reconexão.
O mundo jogável chega na Etapa 2.

## Instalar e rodar no seu computador

Você precisa do Python 3.10 ou mais novo.

```bash
cd ecos-de-eldoria
python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Abra http://localhost:3000.

**Testar sozinho:** abra duas abas. Cada aba conta como um jogador (a identidade fica guardada na aba).
Crie a partida numa aba e entre pelo link na outra.

## Jogar com outra pessoa

**Na mesma rede Wi-Fi:** descubra o IP do seu computador (`ipconfig` no Windows, `ifconfig` ou
`ip a` no Linux/Mac) e peça para a outra pessoa abrir `http://SEU_IP:3000`.
Se não abrir, libere a porta 3000 no firewall.

**De qualquer lugar (link público), sem hospedar nada:** use um túnel, que cria um link
público temporário apontando para o seu computador. Com o servidor rodando:

```bash
# opção 1: Cloudflare (gratuito, sem cadastro)
cloudflared tunnel --url http://localhost:3000

# opção 2: ngrok (precisa de conta gratuita)
ngrok http 3000
```

O comando mostra um endereço `https://...`. Abra-o, crie a partida e mande o link da sala.

**Hospedagem fixa:** serviços como Render, Railway ou Fly.io rodam este projeto com o comando
`uvicorn main:app --host 0.0.0.0 --port $PORT`. Use **uma única instância**: as salas ficam na
memória do servidor, então reiniciar o servidor apaga as salas.

## Testar as salas automaticamente

Com o servidor rodando, em outro terminal:

```bash
pip install aiohttp
python tests/smoke_test.py
```

## Estrutura

```
main.py                  entrada: entrega o site e liga o Socket.IO
server/rooms.py          regras das salas (jogadores, personagens, pronto, início)
server/sockets.py        eventos em tempo real
public/index.html        todas as telas
public/css/style.css     visual
public/js/main.js        liga tudo
public/js/multiplayer/   conexão com o servidor e reconexão
public/js/ui/            telas (preparação, partida, configurações)
public/js/systems/       áudio
public/js/characters/    dados dos personagens
tests/smoke_test.py      teste das salas
```
