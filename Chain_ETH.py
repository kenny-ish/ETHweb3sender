from web3 import Web3,HTTPProvider
import time
from eth_account import Account
import random
import concurrent.futures

url = 'https://eth.llamarpc.com'
web3 = Web3(HTTPProvider(url))
chainId = web3.eth.chain_id

def send(key):

    my_account = Account.from_key(key).address
    target= web3.to_checksum_address('')
    ether = 0
    gas = 3
    gas_priority= 0.0
    gaslimit = random.randint(21000,21000)
    
    data = f''
        
    nonce = web3.eth._get_transaction_count(my_account)
    
    tx = {
        'from': my_account,
        'chainId': chainId,
        'nonce': nonce,
        'to': target,
        'value': web3.to_wei(ether, 'ether'),
        'gas': gaslimit,
        'maxFeePerGas': web3.to_wei(gas, 'gwei'),
        'maxPriorityFeePerGas': web3.to_wei(gas_priority, 'gwei'),
        'data': data
    }

    signed_tx = web3.eth.account.sign_transaction(tx, key)
    tx_hash = web3.eth.send_raw_transaction(signed_tx.rawTransaction)
    print(web3.to_hex(tx_hash))
    print('Your tx was sent')
    time.sleep(3)

if __name__ == '__main__':
    keys = [
            ''
    ]

    with concurrent.futures.ProcessPoolExecutor(max_workers=20) as executor:
            for i in range(len(keys)):
                executor.submit(send, keys[i])