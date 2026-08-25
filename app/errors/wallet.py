class WalletError(Exception):
    pass


class WalletNotFoundError(WalletError):
    pass


class InsufficientFundsError(WalletError):
    pass
