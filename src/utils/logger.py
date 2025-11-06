import sys
import time 
import threading

class LogLevels:
    ANSI_BASE='\033[38;5;'
    BOLD='\033[1m'
    RESET = '\033[0m'
    DEFAULT= f'{ANSI_BASE}7m'
    INFO = f'{ANSI_BASE}230m'
    IMPORTANT = f'{ANSI_BASE}208m'
    WARNING = f'{ANSI_BASE}220m'
    ERROR = f'{ANSI_BASE}196m'
    SUCCESS = f'{ANSI_BASE}46m'
    LOADING = f'{ANSI_BASE}39m'
    
    _LEVEL_COLORS = {
        'info': INFO,
        'important': IMPORTANT,
        'warning': WARNING,
        'loading': LOADING,
        'error': ERROR,
        'success': SUCCESS,
        'default': DEFAULT
    }


def log(message: str, level: str ,end: str='', bold: bool = False) -> None:
    
    level= level.lower().strip()
    color = LogLevels._LEVEL_COLORS.get(level, LogLevels.DEFAULT)
    prefix = f"[{level.upper()}]"
    bold_style = LogLevels.BOLD if bold else ''
    print(f"{bold_style}{color}{prefix}{LogLevels.RESET} {message}{end}")






class LoadingLog:

    def __init__(self, message:str, delay=0.4):
        self.message = message
        self.delay= delay
        self._stop_loading = False
        self._thread = threading.Thread(target=self._animate)
        self._thread.start()
    
    def _animate(self):
        while not self._stop_loading:
            for i in range(4):
                if self._stop_loading:
                    break
                dots = "." * i
                sys.stdout.write(f"\r{LogLevels.LOADING}[LOADING]{LogLevels.RESET} {self.message}{dots}   ")
                sys.stdout.flush()
                time.sleep(self.delay)
        sys.stdout.write("\n")
        sys.stdout.flush()
    
    def stop(self):
        self._stop_loading = True
        self._thread.join()
        
        
                
         
