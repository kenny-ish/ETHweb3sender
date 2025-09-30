from web3 import Web3,HTTPProvider
import time
from eth_account import Account
import concurrent.futures
import random
url = '' #RPC
web3 = Web3(HTTPProvider(url))

def send(key,data):
        my_account = Account.from_key(key).address
        nonce = web3.eth.get_transaction_count(my_account)
#approve
        target = web3.to_checksum_address('')
        data = data

        gas_limit = 300000
        gas = 10
        print(gas)
        bnb = 0

        tx = {
            'chainId': 'bsc',
            'from': my_account,
            'to': target,
            'value': web3.to_wei(bnb, 'ether'),
            'gas': gas_limit,
            'gasPrice': web3.to_wei(gas, 'gwei'),
            'nonce': nonce,
            'data': data
        }

        signed_tx = web3.eth.account.sign_transaction(tx, key)
        tx_hash = web3.eth.send_raw_transaction(signed_tx.rawTransaction)
        print(web3.to_hex(tx_hash))
if __name__ == "__main__":
    keys = [
        ''
    ]
    data = ''
    
            
    send(keys[0],data)