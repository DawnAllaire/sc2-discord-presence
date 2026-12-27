import time, psutil
from pypresence import Presence
from pypresence.exceptions import DiscordNotFound, PipeClosed

CLIENT_ID = "1584835169041518725"
GAME_EXE = "SC2_x64.exe"
POLL_INTERVAL_SECONDS = 5

rpc = None
game_start_time = None

while True:
    sc2_running = any(p.info["name"] == GAME_EXE for p in psutil.process_iter(["name"]))
    
    if sc2_running:
        game_start_time = game_start_time or int(time.time())
        try:
            if rpc is None:
                rpc = Presence(CLIENT_ID)
                rpc.connect()
                rpc.update(start=game_start_time)
        except (DiscordNotFound, PipeClosed, BrokenPipeError, ConnectionError):
            rpc = None
    else:
        game_start_time = None
        if rpc is not None:
            try:
                rpc.close()
            except (PipeClosed, BrokenPipeError, ConnectionError):
                pass
            rpc = None
    time.sleep(POLL_INTERVAL_SECONDS)
