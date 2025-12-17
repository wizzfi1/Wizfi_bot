from utils.logger import setup_logger
from core.mt5_connector import MT5Connector

def main():
    setup_logger()

    mt5_conn = MT5Connector()
    mt5_conn.connect()

    print("Infrastructure ready. Strategy not yet loaded.")

if __name__ == "__main__":
    main()
