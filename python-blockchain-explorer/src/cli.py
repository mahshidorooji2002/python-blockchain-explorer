import click
from rich.console import Console
from src.rpc import EthereumRPC

console = Console()
rpc = EthereumRPC()


@click.group()
def cli():
    """Python Blockchain Explorer CLI"""
    pass


@cli.command()
def block_number():
    """Show latest block number"""
    console.print(f"Latest block: {rpc.get_block_number()}")


@cli.command()
@click.argument("block", default="latest")
def block(block):
    """Show block details"""
    data = rpc.get_block(block)
    console.print(f"Hash: {data.get('hash')}")
    console.print(f"Number: {int(data.get('number', '0x0'), 16)}")
    console.print(f"Transactions: {len(data.get('transactions', []))}")
    console.print(f"Timestamp: {int(data.get('timestamp', '0x0'), 16)}")


@cli.command()
@click.argument("address")
def balance(address):
    """Get ETH balance of an address"""
    bal = rpc.get_balance(address)
    console.print(f"Balance: {bal} ETH")


if __name__ == "__main__":
    cli()
