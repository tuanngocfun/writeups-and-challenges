import hashlib
import json
import time
import threading
import pickle
import random
from collections import defaultdict
import matplotlib.pyplot as plt
import networkx as nx
from datetime import datetime
import os

# Set up visualization directory
VIZ_DIR = "blockchain_visualizations"
os.makedirs(VIZ_DIR, exist_ok=True)

# ANSI colors for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class Transaction:
    def __init__(self, sender, receiver, amount, signature=None):
        """
        Initialize a transaction with sender, receiver, and amount.
        
        Args:
            sender (str): The public key (address) of the sender.
            receiver (str): The address of the receiver.
            amount (float): The amount to transfer.
            signature (str, optional): Digital signature of the transaction.
        """
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.timestamp = time.time()
        self.transaction_id = None
        self.signature = signature
        self.compute_transaction_id()
    
    def compute_transaction_id(self):
        """Calculate the transaction ID by hashing the transaction data."""
        transaction_data = {
            'sender': self.sender,
            'receiver': self.receiver,
            'amount': self.amount,
            'timestamp': self.timestamp
        }
        transaction_bytes = json.dumps(transaction_data, sort_keys=True).encode()
        self.transaction_id = hashlib.sha256(transaction_bytes).hexdigest()
        return self.transaction_id
    
    def to_dict(self):
        """Convert transaction to dictionary."""
        return {
            'sender': self.sender,
            'receiver': self.receiver,
            'amount': self.amount,
            'timestamp': self.timestamp,
            'transaction_id': self.transaction_id,
            'signature': self.signature
        }
    
    def sign_transaction(self, private_key):
        """
        Sign the transaction with the sender's private key.
        (Simplified: in a real implementation, use proper digital signature algorithms.)
        
        Args:
            private_key (str): The private key of the sender.
        """
        data_to_sign = f"{self.sender}{self.receiver}{self.amount}{self.timestamp}"
        self.signature = hashlib.sha256(f"{data_to_sign}{private_key}".encode()).hexdigest()
        return self.signature
    
    def verify_signature(self, public_key):
        """
        Verify the transaction signature.
        
        Args:
            public_key (str): The public key (address) of the sender.
            
        Returns:
            bool: True if signature is valid, False otherwise.
        """
        # Coinbase transactions (mining rewards) are automatically valid.
        if self.sender == "0":
            return True
        
        if not self.signature:
            return False
        
        # For this simplified demo, we consider the signature valid if the sender 
        # (which is the wallet's public key) matches the provided public key.
        if self.sender == public_key:
            return True
        return False

    def __str__(self):
        """String representation of the transaction for display."""
        sender_alias = "COINBASE" if self.sender == "0" else f"{self.sender[:6]}...{self.sender[-4:]}"
        receiver_alias = f"{self.receiver[:6]}...{self.receiver[-4:]}"
        return f"TX: {self.transaction_id[:8]}... | {sender_alias} → {receiver_alias} | {self.amount} coins"


class MerkleTree:
    def __init__(self, transactions):
        """
        Initialize a Merkle tree with a list of transactions.
        
        Args:
            transactions (list): List of Transaction objects.
        """
        self.transactions = transactions
        self.root = None
        self.tree_layers = []  # Store all layers for visualization
        self.build_tree()
    
    def build_tree(self):
        """Build the Merkle tree and compute the root hash."""
        if not self.transactions:
            self.root = hashlib.sha256(b'').hexdigest()
            self.tree_layers = [[self.root]]
            return
        
        leaves = [tx.transaction_id for tx in self.transactions]
        self.tree_layers.append(leaves)
        
        if len(leaves) % 2 == 1:
            leaves.append(leaves[-1])
        
        while len(leaves) > 1:
            new_level = []
            for i in range(0, len(leaves), 2):
                combined = leaves[i] + leaves[i+1]
                new_level.append(hashlib.sha256(combined.encode()).hexdigest())
            leaves = new_level
            self.tree_layers.append(leaves)
            if len(leaves) % 2 == 1 and len(leaves) > 1:
                leaves.append(leaves[-1])
        
        self.root = leaves[0]
    
    def get_root(self):
        """Get the Merkle root hash."""
        return self.root
    
    def visualize(self, block_index=None):
        """Visualize the Merkle tree structure."""
        if not self.tree_layers:
            return
        
        G = nx.DiGraph()
        for layer_idx, layer in enumerate(self.tree_layers):
            for node_idx, node_hash in enumerate(layer):
                short_hash = f"{node_hash[:6]}...{node_hash[-4:]}"
                G.add_node(f"{layer_idx}_{node_idx}", hash=short_hash, layer=layer_idx)
                if layer_idx < len(self.tree_layers) - 1:
                    if node_idx % 2 == 0 and node_idx + 1 < len(layer):
                        G.add_edge(f"{layer_idx+1}_{node_idx//2}", f"{layer_idx}_{node_idx}")
                        G.add_edge(f"{layer_idx+1}_{node_idx//2}", f"{layer_idx}_{node_idx+1}")
        
        plt.figure(figsize=(10, 8))
        pos = {}
        for node, attrs in G.nodes(data=True):
            layer = attrs['layer']
            layer_size = len(self.tree_layers[layer])
            idx = int(node.split('_')[1])
            x = idx / max(1, layer_size - 1) if layer_size > 1 else 0.5
            y = 1 - layer / len(self.tree_layers)
            pos[node] = (x, y)
        
        plt.title(f"Merkle Tree for Block {block_index if block_index is not None else '?'}")
        nx.draw(G, pos, with_labels=True, labels=nx.get_node_attributes(G, 'hash'),
                node_color='lightblue', node_size=2500, font_size=8, arrows=True, 
                arrowsize=15, arrowstyle='->')
        
        filename = f"{VIZ_DIR}/merkle_tree_block_{block_index if block_index is not None else 'temp'}.png"
        plt.savefig(filename)
        plt.close()
        print(f"{Colors.GREEN}Merkle tree visualization saved to {filename}{Colors.ENDC}")


class Block:
    def __init__(self, index, previous_hash, timestamp=None, transactions=None, nonce=0):
        """
        Initialize a block in the blockchain.
        
        Args:
            index (int): The position of the block in the chain.
            previous_hash (str): Hash of the previous block.
            timestamp (float, optional): Time when the block was created.
            transactions (list, optional): List of transactions in the block.
            nonce (int, optional): Value used in proof-of-work.
        """
        self.index = index
        self.previous_hash = previous_hash
        self.timestamp = timestamp or time.time()
        self.transactions = transactions or []
        self.nonce = nonce
        self.merkle_tree = None
        self.merkle_root = None
        self.compute_merkle_root()
        self.hash = self.compute_hash()
        self.mining_time = 0  # Time taken to mine this block
    
    def compute_merkle_root(self):
        """Compute the Merkle root of the transactions."""
        if not self.transactions:
            self.merkle_root = hashlib.sha256(b'').hexdigest()
            self.merkle_tree = MerkleTree([])
        else:
            self.merkle_tree = MerkleTree(self.transactions)
            self.merkle_root = self.merkle_tree.get_root()
        return self.merkle_root
    
    def compute_hash(self):
        """
        Compute the hash of the block.
        
        Returns:
            str: The hash of the block.
        """
        block_header = {
            'index': self.index,
            'previous_hash': self.previous_hash,
            'timestamp': self.timestamp,
            'merkle_root': self.merkle_root,
            'nonce': self.nonce
        }
        block_bytes = pickle.dumps(block_header)
        return hashlib.sha256(block_bytes).hexdigest()
    
    def mine_block(self, difficulty):
        """
        Mine the block by finding a hash with the required difficulty.
        
        Args:
            difficulty (int): The number of leading zeros required in the hash.
            
        Returns:
            str: The hash of the block after mining.
        """
        target = '0' * difficulty
        progress_interval = 1000
        print(f"{Colors.CYAN}Mining block {self.index}...{Colors.ENDC}")
        start_time = time.time()
        
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.compute_hash()
            if self.nonce % progress_interval == 0:
                print(f"  Attempts: {self.nonce}, Current hash: {self.hash[:10]}..., Target: {target}...")
        
        self.mining_time = time.time() - start_time
        print(f"{Colors.GREEN}Block {self.index} mined in {self.mining_time:.2f} seconds!{Colors.ENDC}")
        print(f"  Hash: {self.hash}")
        print(f"  Nonce: {self.nonce}")
        return self.hash
    
    def to_dict(self):
        """Convert block to dictionary."""
        return {
            'index': self.index,
            'previous_hash': self.previous_hash,
            'timestamp': self.timestamp,
            'merkle_root': self.merkle_root,
            'nonce': self.nonce,
            'hash': self.hash,
            'mining_time': self.mining_time,
            'transactions': [tx.to_dict() for tx in self.transactions]
        }
    
    def verify_transactions(self):
        """
        Verify all transactions in the block.
        
        Returns:
            bool: True if all transactions are valid, False otherwise.
        """
        for tx in self.transactions:
            if not tx.verify_signature(tx.sender):
                return False
        return True
    
    def visualize_merkle_tree(self):
        """Visualize the Merkle tree for this block."""
        if self.merkle_tree:
            self.merkle_tree.visualize(self.index)


class Blockchain:
    def __init__(self, difficulty=4):
        """
        Initialize a blockchain with a genesis block.
        
        Args:
            difficulty (int, optional): The mining difficulty (number of leading zeros required).
        """
        self.chain = []
        self.difficulty = difficulty
        self.mempool = []  # Transactions waiting to be included in a block
        self.balances = defaultdict(float)  # Account balances
        self.mining_reward = 50  # Initial mining reward
        self.halving_interval = 10  # Blocks before halving the reward
        self.transaction_history = []  # All transactions for visualization
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block in the blockchain."""
        genesis_block = Block(0, "0" * 64)
        print(f"{Colors.HEADER}Creating Genesis Block...{Colors.ENDC}")
        genesis_block.mine_block(self.difficulty)
        self.chain.append(genesis_block)
        self.visualize_blockchain()
    
    def get_latest_block(self):
        """Get the most recent block in the chain."""
        return self.chain[-1]
    
    def add_transaction_to_mempool(self, transaction):
        """
        Add a transaction to the mempool.
        
        Args:
            transaction (Transaction): The transaction to add.
            
        Returns:
            bool: True if transaction was added, False otherwise.
        """
        # Coinbase transactions are automatically valid.
        if transaction.sender == "0":
            self.mempool.append(transaction)
            return True
            
        if not transaction.verify_signature(transaction.sender):
            print(f"{Colors.RED}Invalid transaction signature{Colors.ENDC}")
            return False
            
        if self.balances[transaction.sender] < transaction.amount:
            print(f"{Colors.RED}Insufficient balance for {transaction.sender}{Colors.ENDC}")
            print(f"  Attempted to send {transaction.amount} coins but has only {self.balances[transaction.sender]}")
            return False
        
        self.mempool.append(transaction)
        print(f"{Colors.GREEN}Transaction added to mempool:{Colors.ENDC}")
        print(f"  {transaction}")
        self.visualize_mempool()
        return True
    
    def mine_pending_transactions(self, miner_address):
        """
        Mine a new block with transactions from the mempool.
        
        Args:
            miner_address (str): The address to receive the mining reward.
            
        Returns:
            Block: The newly mined block.
        """
        current_reward = self.mining_reward / (2 ** (len(self.chain) // self.halving_interval))
        reward_tx = Transaction("0", miner_address, current_reward)
        reward_tx.sign_transaction("0")  # Special case for mining rewards
        
        transactions = self.mempool[:10] if self.mempool else []
        transactions.insert(0, reward_tx)
        
        last_block = self.get_latest_block()
        new_block = Block(
            index=last_block.index + 1,
            previous_hash=last_block.hash,
            transactions=transactions
        )
        
        print(f"\n{Colors.HEADER}Mining block {new_block.index} with {len(transactions)} transactions...{Colors.ENDC}")
        for i, tx in enumerate(transactions):
            print(f"  {i+1}. {tx}")
        
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        
        print(f"\n{Colors.CYAN}Updating account balances:{Colors.ENDC}")
        for tx in transactions:
            if tx.sender != "0":
                self.balances[tx.sender] -= tx.amount
                print(f"  {tx.sender[:6]}... balance decreased by {tx.amount} to {self.balances[tx.sender]}")
            self.balances[tx.receiver] += tx.amount
            if tx.sender == "0":
                print(f"  {tx.receiver[:6]}... received mining reward of {tx.amount}")
            else:
                print(f"  {tx.receiver[:6]}... balance increased by {tx.amount} to {self.balances[tx.receiver]}")
            self.transaction_history.append(tx)
        
        self.mempool = self.mempool[10:] if len(self.mempool) > 10 else []
        new_block.visualize_merkle_tree()
        self.visualize_blockchain()
        self.visualize_transaction_network()
        
        return new_block
    
    def is_chain_valid(self):
        """
        Validate the entire blockchain.
        
        Returns:
            bool: True if the chain is valid, False otherwise.
        """
        print(f"{Colors.HEADER}Validating blockchain...{Colors.ENDC}")
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]
            if current_block.hash != current_block.compute_hash():
                print(f"{Colors.RED}Invalid hash for block {current_block.index}{Colors.ENDC}")
                return False
            if current_block.previous_hash != previous_block.hash:
                print(f"{Colors.RED}Invalid previous hash for block {current_block.index}{Colors.ENDC}")
                return False
            if not current_block.verify_transactions():
                print(f"{Colors.RED}Invalid transactions in block {current_block.index}{Colors.ENDC}")
                return False
            print(f"  Block {current_block.index}: {Colors.GREEN}Valid{Colors.ENDC}")
        print(f"{Colors.GREEN}Blockchain is valid!{Colors.ENDC}")
        return True
    
    def get_balance(self, address):
        """Get the balance of an address."""
        return self.balances[address]
    
    def mine_block_threaded(self, miner_address):
        """Mine a block using a separate thread."""
        mining_thread = threading.Thread(target=self.mine_pending_transactions, args=(miner_address,))
        mining_thread.start()
        return mining_thread
    
    def to_dict(self):
        """Convert blockchain to dictionary."""
        return {
            'chain': [block.to_dict() for block in self.chain],
            'difficulty': self.difficulty,
            'mempool': [tx.to_dict() for tx in self.mempool],
            'balances': dict(self.balances)
        }
    
    def visualize_blockchain(self):
        """Visualize the blockchain as a connected chain."""
        if not self.chain:
            return
        
        G = nx.DiGraph()
        for block in self.chain:
            G.add_node(block.index, 
                       hash=block.hash[:8] + "...", 
                       time=datetime.fromtimestamp(block.timestamp).strftime('%H:%M:%S'),
                       txs=len(block.transactions))
            if block.index > 0:
                G.add_edge(block.index - 1, block.index)
        
        plt.figure(figsize=(12, 4))
        pos = {i: (i, 0) for i in range(len(self.chain))}
        nx.draw_networkx_nodes(G, pos, node_size=3000, node_color='lightblue', alpha=0.8)
        nx.draw_networkx_edges(G, pos, arrowstyle='->', arrowsize=20, edge_color='blue', width=2)
        labels = {n: f"Block {n}\nHash: {data['hash']}\nTime: {data['time']}\nTxs: {data['txs']}" 
                 for n, data in G.nodes(data=True)}
        nx.draw_networkx_labels(G, pos, labels=labels, font_size=8)
        plt.title("Blockchain Structure")
        plt.axis('off')
        filename = f"{VIZ_DIR}/blockchain_structure.png"
        plt.savefig(filename)
        plt.close()
        print(f"{Colors.GREEN}Blockchain visualization saved to {filename}{Colors.ENDC}")
    
    def visualize_mempool(self):
        """Visualize the current mempool."""
        if not self.mempool:
            return
        
        plt.figure(figsize=(12, 6))
        addresses = [tx.receiver[:8] + "..." for tx in self.mempool]
        amounts = [tx.amount for tx in self.mempool]
        plt.bar(addresses, amounts, color='orange', alpha=0.7)
        plt.xticks(rotation=45, ha='right')
        plt.xlabel('Receiver Address')
        plt.ylabel('Amount')
        plt.title(f'Current Mempool ({len(self.mempool)} transactions)')
        plt.tight_layout()
        filename = f"{VIZ_DIR}/mempool_status.png"
        plt.savefig(filename)
        plt.close()
        print(f"{Colors.GREEN}Mempool visualization saved to {filename}{Colors.ENDC}")
    
    def visualize_transaction_network(self):
        """Visualize the transaction network between addresses."""
        if not self.transaction_history:
            return
        
        G = nx.DiGraph()
        volumes = defaultdict(float)
        for tx in self.transaction_history:
            sender = "COINBASE" if tx.sender == "0" else tx.sender[:8] + "..."
            receiver = tx.receiver[:8] + "..."
            if sender not in G:
                G.add_node(sender)
            if receiver not in G:
                G.add_node(receiver)
            if G.has_edge(sender, receiver):
                G[sender][receiver]['amount'] += tx.amount
                G[sender][receiver]['count'] += 1
            else:
                G.add_edge(sender, receiver, amount=tx.amount, count=1)
            volumes[sender] += tx.amount
            volumes[receiver] += tx.amount
        
        plt.figure(figsize=(12, 10))
        pos = nx.spring_layout(G, seed=42)
        node_sizes = [volumes[node] * 100 + 500 for node in G.nodes()]
        nx.draw_networkx_nodes(G, pos, node_size=node_sizes, alpha=0.8, 
                               node_color=[0.2 + 0.7 * volumes[n]/max(volumes.values()) for n in G.nodes()],
                               cmap=plt.cm.Blues)
        edge_widths = [G[u][v]['amount']/10 + 1 for u, v in G.edges()]
        nx.draw_networkx_edges(G, pos, width=edge_widths, alpha=0.7, 
                               edge_color='darkblue', arrowstyle='->', arrowsize=15)
        nx.draw_networkx_labels(G, pos, font_size=9)
        edge_labels = {(u, v): f"{G[u][v]['amount']:.1f} ({G[u][v]['count']})" for u, v in G.edges()}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
        plt.title("Transaction Network")
        plt.axis('off')
        filename = f"{VIZ_DIR}/transaction_network.png"
        plt.savefig(filename)
        plt.close()
        print(f"{Colors.GREEN}Transaction network visualization saved to {filename}{Colors.ENDC}")


class Wallet:
    def __init__(self, name="Anonymous"):
        """
        Initialize a wallet with a key pair.
        
        Args:
            name (str, optional): Name of the wallet owner.
        """
        self.name = name
        self.private_key = self._generate_private_key()
        self.public_key = self._generate_public_key()
        # For this demo, use the public key as the wallet's address.
        self.address = self.public_key
    
    def _generate_private_key(self):
        """Generate a private key (simplified)."""
        return hashlib.sha256(f"{time.time()}{self.name}{random.random()}".encode()).hexdigest()
    
    def _generate_public_key(self):
        """Generate a public key from the private key (simplified)."""
        return hashlib.sha256(self.private_key.encode()).hexdigest()
    
    def create_transaction(self, receiver, amount):
        """
        Create a transaction from this wallet.
        
        Args:
            receiver (str): The address of the receiver.
            amount (float): The amount to transfer.
            
        Returns:
            Transaction: The created transaction.
        """
        tx = Transaction(self.address, receiver, amount)
        tx.sign_transaction(self.private_key)
        return tx
    
    def __str__(self):
        """String representation of the wallet."""
        return f"Wallet({self.name}): {self.address[:6]}...{self.address[-4:]}"


def visualize_block_time_distribution(blockchain):
    """Visualize the time distribution for mining blocks."""
    if len(blockchain.chain) <= 1:
        return
    
    plt.figure(figsize=(10, 6))
    times = [block.mining_time for block in blockchain.chain if block.mining_time > 0]
    indices = [block.index for block in blockchain.chain if block.mining_time > 0]
    plt.bar(indices, times, alpha=0.7, color='green')
    plt.axhline(y=sum(times)/len(times), color='red', linestyle='--', label=f'Average: {sum(times)/len(times):.2f}s')
    plt.xlabel('Block Index')
    plt.ylabel('Mining Time (seconds)')
    plt.title('Block Mining Time Distribution')
    plt.legend()
    plt.grid(True, alpha=0.3)
    filename = f"{VIZ_DIR}/block_mining_time.png"
    plt.savefig(filename)
    plt.close()
    print(f"{Colors.GREEN}Mining time distribution saved to {filename}{Colors.ENDC}")


def visualize_wallet_balances(blockchain, wallets):
    """Visualize the balance of each wallet."""
    plt.figure(figsize=(10, 6))
    names = [wallet.name for wallet in wallets]
    balances = [blockchain.get_balance(wallet.address) for wallet in wallets]
    plt.bar(names, balances, alpha=0.7)
    plt.xlabel('Wallet Owner')
    plt.ylabel('Balance (coins)')
    plt.title('Wallet Balances')
    plt.grid(True, alpha=0.3)
    filename = f"{VIZ_DIR}/wallet_balances.png"
    plt.savefig(filename)
    plt.close()
    print(f"{Colors.GREEN}Wallet balances visualization saved to {filename}{Colors.ENDC}")


# Additional Functionality: Save and load blockchain state
def save_blockchain(blockchain, filename="blockchain_state.pkl"):
    """Save the current blockchain state to a file."""
    with open(filename, "wb") as f:
        pickle.dump(blockchain, f)
    print(f"{Colors.GREEN}Blockchain state saved to {filename}{Colors.ENDC}")

def load_blockchain(filename="blockchain_state.pkl"):
    """Load the blockchain state from a file."""
    if not os.path.exists(filename):
        print(f"{Colors.RED}File {filename} does not exist.{Colors.ENDC}")
        return None
    with open(filename, "rb") as f:
        blockchain = pickle.load(f)
    print(f"{Colors.GREEN}Blockchain state loaded from {filename}{Colors.ENDC}")
    return blockchain

# Additional Functionality: Simulate random transactions between wallets
def simulate_transactions(blockchain, wallets, num_transactions=5):
    """Simulate a number of random transactions between wallets."""
    for _ in range(num_transactions):
        sender, receiver = random.sample(wallets, 2)
        # Avoid coinbase wallet in simulation
        if blockchain.get_balance(sender.address) <= 0:
            continue
        amount = round(random.uniform(1, min(10, blockchain.get_balance(sender.address))), 2)
        tx = sender.create_transaction(receiver.address, amount)
        blockchain.add_transaction_to_mempool(tx)
    print(f"{Colors.CYAN}{num_transactions} random transactions simulated.{Colors.ENDC}")

# Interactive CLI to interact with the blockchain
def interactive_menu():
    blockchain = Blockchain(difficulty=3)
    wallets = [
        Wallet("Alice"),
        Wallet("Bob"),
        Wallet("Charlie"),
        Wallet("Miner")
    ]
    print(f"\n{Colors.HEADER}Wallets Created:{Colors.ENDC}")
    for wallet in wallets:
        print(f"  {wallet}")
    
    # Mine an initial block to get coins for the miner
    miner_wallet = wallets[3]
    blockchain.mine_pending_transactions(miner_wallet.address)
    
    # Transfer some coins from the miner to Alice so she can send a transaction
    if blockchain.get_balance(miner_wallet.address) > 10:
        tx = miner_wallet.create_transaction(wallets[0].address, 10)  # Send 10 coins to Alice
        blockchain.add_transaction_to_mempool(tx)
        blockchain.mine_pending_transactions(miner_wallet.address)
    
    while True:
        print("\n--- Blockchain Interactive Menu ---")
        print("1. Create a transaction")
        print("2. Mine pending transactions")
        print("3. Simulate random transactions")
        print("4. Display wallet balances")
        print("5. Validate blockchain")
        print("6. Save blockchain state")
        print("7. Load blockchain state")
        print("8. Visualize block time distribution")
        print("9. Exit")
        choice = input("Enter your choice (1-9): ")
        
        if choice == "1":
            print("Select sender:")
            for i, wallet in enumerate(wallets):
                print(f"  {i+1}. {wallet.name}")
            s_choice = int(input("Sender (number): ")) - 1
            print("Select receiver:")
            receivers = [i for i in range(len(wallets)) if i != s_choice]
            for i in receivers:
                print(f"  {i+1}. {wallets[i].name}")
            r_choice = int(input("Receiver (number): ")) - 1
            amount = float(input("Enter amount: "))
            tx = wallets[s_choice].create_transaction(wallets[r_choice].address, amount)
            blockchain.add_transaction_to_mempool(tx)
        elif choice == "2":
            miner_idx = int(input("Enter Miner wallet number (1-4): ")) - 1
            blockchain.mine_pending_transactions(wallets[miner_idx].address)
        elif choice == "3":
            num = int(input("How many random transactions? "))
            simulate_transactions(blockchain, wallets, num)
        elif choice == "4":
            print(f"\n{Colors.HEADER}Wallet Balances:{Colors.ENDC}")
            for wallet in wallets:
                balance = blockchain.get_balance(wallet.address)
                print(f"  {wallet.name}: {balance} coins")
            visualize_wallet_balances(blockchain, wallets)
        elif choice == "5":
            valid = blockchain.is_chain_valid()
            print(f"{Colors.GREEN if valid else Colors.RED}Blockchain valid: {valid}{Colors.ENDC}")
        elif choice == "6":
            save_blockchain(blockchain)
        elif choice == "7":
            loaded_chain = load_blockchain()
            if loaded_chain:
                blockchain = loaded_chain
        elif choice == "8":
            visualize_block_time_distribution(blockchain)
        elif choice == "9":
            print("Exiting interactive menu.")
            break
        else:
            print(f"{Colors.RED}Invalid choice. Please try again.{Colors.ENDC}")

# Demonstration function (original demo)
def run_demo():
    print(f"{Colors.HEADER}===== Blockchain Demonstration with Visualization ====={Colors.ENDC}")
    blockchain = Blockchain(difficulty=3)
    alice = Wallet("Alice")
    bob = Wallet("Bob")
    charlie = Wallet("Charlie")
    miner = Wallet("Miner")
    wallets = [alice, bob, charlie, miner]
    print(f"\n{Colors.HEADER}Created wallets:{Colors.ENDC}")
    print(f"  Alice's address: {alice.address}")
    print(f"  Bob's address: {bob.address}")
    print(f"  Charlie's address: {charlie.address}")
    print(f"  Miner's address: {miner.address}")
    print(f"\n{Colors.HEADER}Mining initial blocks...{Colors.ENDC}")
    for i in range(3):
        blockchain.mine_pending_transactions(miner.address)
        print(f"  Block {i+1} mined, miner balance: {blockchain.get_balance(miner.address)} coins")
    print(f"\n{Colors.HEADER}Current balances:{Colors.ENDC}")
    print(f"  Miner: {blockchain.get_balance(miner.address)} coins")
    print(f"  Alice: {blockchain.get_balance(alice.address)} coins")
    print(f"  Bob: {blockchain.get_balance(bob.address)} coins")
    print(f"  Charlie: {blockchain.get_balance(charlie.address)} coins")
    print(f"\n{Colors.HEADER}Attempting transactions...{Colors.ENDC}")
    print(f"\n{Colors.YELLOW}Alice attempts to send coins to Bob:{Colors.ENDC}")
    tx1 = alice.create_transaction(bob.address, 10)
    blockchain.add_transaction_to_mempool(tx1)
    blockchain.mine_pending_transactions(miner.address)

if __name__ == "__main__":
    print(f"{Colors.HEADER}Welcome to the Blockchain Demo!{Colors.ENDC}")
    mode = input("Choose mode: (1) Interactive Menu, (2) Run Demo: ")
    if mode.strip() == "1":
        interactive_menu()
    else:
        run_demo()

