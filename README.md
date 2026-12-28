# Connect Four with AI

A desktop Connect Four game in Python: play against two AI opponents, or against another person over the network. High school final project, 2024.

- **Two AI opponents:** Minimax with alpha-beta pruning, and Monte Carlo Tree Search (MCTS), each with five difficulty levels
- **Online play:** a TCP client and server, with the server validating every move
- **Accounts:** registration and login, player rating, friends, invitations and a leaderboard
- **In-game advice:** spend in-game money to ask a bot for its recommended move

## Run it

```bash
pip install -r requirements.txt
python Main.py
```

Tkinter is included with the standard Python installer. Register a user on the first screen, then log in.

**Two computers:** set `CONNECT4_HOST` to the LAN address of the machine that hosts the game, on both computers. The first player to choose *Play Online* starts the server.

```powershell
$env:CONNECT4_HOST = "192.168.1.20"; python Main.py
```

**Tests:**

```bash
python -m unittest discover -s tests
```

## How the bots work

**Minimax (`minmax.py`)** searches 2 to 6 moves ahead and prunes with alpha-beta. When it reaches the depth limit it scores the position by counting open twos and threes in every window of four, with a bonus for the center columns.

**MCTS (`MCTS.py`)** has no evaluation function. It plays random games from the current position (1,000 to 16,000 per move, depending on difficulty) and uses UCT to decide which moves deserve more simulations.

| | Minimax | MCTS |
|---|---|---|
| Needs game knowledge | Yes, a scoring function | No, only the rules |
| Difficulty is set by | Search depth | Number of simulations |
| Same position, same move | Almost always | Not necessarily |

## Structure

| File | Role |
|---|---|
| `Main.py` | Entry point, screen flow and online client |
| `game.py` | Game loop against the bots |
| `board.py` | Board state and win detection |
| `minmax.py`, `MCTS.py` | The AI opponents |
| `server.py` | TCP server: one game, two clients |
| `user_management.py` | Accounts, rating, friends and invitations |
| `gui.py` | Tkinter screens |

Passwords are hashed with bcrypt, and the hash is then encrypted with a key that is generated on the first run and stays on your machine.

## Known limitations

- Messages from the server are serialized with `pickle`, which is only safe between computers that trust each other. JSON would be the right choice for a public server.
- The server hosts a single game at a time.
- Users are stored in a local CSV file, so accounts are not shared between computers.
