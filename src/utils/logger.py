try:
    import colorama

    colorama.init()
except ImportError:
    pass


class Logger:
    # ANSI-коды для цветов
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'

    @staticmethod
    def info(message):
        print(f'ℹ️  {Logger.CYAN}[INFO]{Logger.RESET} {message}')

    @staticmethod
    def action(type, message):
        print(f'✨ {Logger.MAGENTA}[{type.upper()}]{Logger.RESET} {message}')

    @staticmethod
    def warn(message):
        print(f'⚠️ {Logger.YELLOW}[WARN] {message}{Logger.RESET}')

    @staticmethod
    def error(message):
        print(f'❌ {Logger.RED}[ERROR] {message}{Logger.RESET}')
