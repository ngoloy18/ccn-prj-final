# Bucket Catch – CCN Final Project

## Project Overview

This project is a client-server Bucket Catch game developed using Python, Pygame, and TCP socket programming for CS 35201 – Computer Communication Networks at Kent State University.

The server displays the game and manages its mechanics, while the client sends keyboard inputs to control the bucket remotely.

## Features

- TCP client-server communication
- Multithreading for networking and game display
- Smooth bucket movement using WASD
- Randomly generated falling objects
- Increasing falling object and bucket speeds
- Collision detection
- Real-time scoreboard
- Game over when an object reaches the bottom
- Restart functionality

## Requirements

- Python 3
- Pygame
- Pynput
- Two computers connected to the same network

## Installation

Clone the repository:

```bash
git clone https://github.com/ngoloy18/ccn-prj-final.git
cd ccn-prj-final
```

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## How to Run

### Server

Find the server computer's IP address.

On macOS:

```bash
ipconfig getifaddr en0
```

On Windows:

```bash
ipconfig
```

Start the server:

```bash
python GameServer.py
```

### Client

On the second computer, run:

```bash
python GameClient.py SERVER_IP
```

Replace `SERVER_IP` with the actual IP address of the server computer.

For macOS, `clientGameMac.py` can also be used.

To test both programs on the same computer, use `127.0.0.1` as the server IP.

The server uses TCP port 12345.

## Game Controls

| Key | Action |
|---|---|
| W | Move up |
| A | Move left |
| S | Move down |
| D | Move right |
| R | Restart after game over |
| Q | Quit |

## Game Rules

The player must catch as many falling objects as possible. Each successful catch increases the score and gradually increases the speed of both the falling objects and the bucket. The game ends when an object reaches the bottom of the screen.

## Project Files

| File | Description |
|---|---|
| GameServer.py | Server, game logic, graphics, and networking |
| GameClient.py | Client keyboard controls |
| clientGameMac.py | macOS-compatible client |
| requirements.txt | Required Python libraries |
| README.md | Project documentation |

## Testing

The project was successfully tested using a MacBook as the server and a Windows laptop as the client.

## Author

Tan Manh (Loy) Ngo

Kent State University

CS 35201 – Computer Communication Networks

Fall 2026