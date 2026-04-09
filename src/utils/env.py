import os


class Env:
    @staticmethod
    def str(name, default_value=None):
        return os.getenv(name, default_value)

    @staticmethod
    def float(name, default_value):
        try:
            val = os.getenv(name, default_value)
            if val is None:
                return default_value
            return float(val)
        except (ValueError, TypeError):
            print(f'Error: {name} should be a float! Default value is used: {default_value}')
            return default_value
