import requests
from typing import Any, Dict, Optional

DEFAULT_RPC = "https://eth.llamarpc.com"


class EthereumRPC:
    def __init__(self, rpc_url: str = DEFAULT_RPC):
        self.rpc_url = rpc_url

    def _call(self, method: str, params: list) -> Any:
        payload = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
        resp = requests.post(self.rpc_url, json=payload, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        if "error" in data:
            raise RuntimeError(data["error"])
        return data["result"]

    def get_block_number(self) -> int:
        return int(self._call("eth_blockNumber", []), 16)

    def get_block(self, block: str | int = "latest", full_tx: bool = False) -> Dict:
        if isinstance(block, int):
            block = hex(block)
        return self._call("eth_getBlockByNumber", [block, full_tx])

    def get_transaction(self, tx_hash: str) -> Dict:
        return self._call("eth_getTransactionByHash", [tx_hash])

    def get_balance(self, address: str, block: str = "latest") -> str:
        result = self._call("eth_getBalance", [address, block])
        return str(int(result, 16) / 1e18)

    def get_transaction_count(self, address: str) -> int:
        return int(self._call("eth_getTransactionCount", [address, "latest"]), 16)
