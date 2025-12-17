import MetaTrader5 as mt5
from config.mt5_config import MT5_LOGIN, MT5_PASSWORD, MT5_SERVER, MT5_PATH

class MT5Connector:

    def __init__(self):
        self.connected = False

    def connect(self):
        if not mt5.initialize(path=MT5_PATH):
            raise RuntimeError("MT5 initialization failed")

        authorized = mt5.login(
            login=MT5_LOGIN,
            password=MT5_PASSWORD,
            server=MT5_SERVER
        )

        if not authorized:
            raise RuntimeError("MT5 login failed")

        self.connected = True
        print("MT5 connected successfully")

    def shutdown(self):
        mt5.shutdown()
