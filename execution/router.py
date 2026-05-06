from execution.oanda import OandaBroker

def get_broker(name, **kwargs):
    if name == "oanda":
        return OandaBroker(kwargs["token"], kwargs.get("account_id",""), practice=True)
    else:
        raise ValueError(f"Unknown broker {name}")

