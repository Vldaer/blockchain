import hashlib
import time

# 1. Initialize the blockchain list
blockchain = []

# 2. Create the Genesis Block (The first block) manually
print("Mining Genesis Block...")
genesis_data = {
    "height": 0,
    "prev_hash": "0" * 64,
    "transactions": "Genesis Block",
    "n": 0
}   

# Mining the Genesis block
# We loop until the hash starts with four zeros "0000"
while True:
    # Prepare data string for hashing
    data_string = str(genesis_data["height"]) + \
                  genesis_data["prev_hash"] + \
                  genesis_data["transactions"] + \
                  str(genesis_data["n"])
    
    # Double SHA-256 Hashing
    first_round = hashlib.sha256(data_string.encode()).digest()
    block_hash = hashlib.sha256(first_round).hexdigest()
    
    # Check if we found a valid hash
    if block_hash.startswith("0000"):
        print("Genesis Block Mined! Hash: " + block_hash)
        genesis_data["hash"] = block_hash
        blockchain.append(genesis_data)
        break
    else:
        # If not, increment n and try again
        genesis_data["n"] += 1


# 3. Start the main loop to mine new blocks forever
while True:
    # Get the previous block to link the chain
    last_block = blockchain[-1]
        
    # Prepare new block data
    new_height = last_block["height"] + 1
    prev_hash = last_block["hash"]
    transaction = "Transaction Data" + str(new_height)
    n = 0
        
    print("Mining block",new_height,"...")
    start_time = time.time()

    # Mining Loop
    while True:
        # Combine data fields into a single string
        block_content = str(new_height) + prev_hash + transaction + str(n)
            
        # Perform Double SHA-256 Hash
        round1 = hashlib.sha256(block_content.encode()).digest()
        current_hash = hashlib.sha256(round1).hexdigest()
            
        # Check Difficulty (Must start with 0000)
        if current_hash.startswith("0000"):
            end_time = time.time()
            print("Success! Hash: ", current_hash)
            print("Time taken: ", end_time - start_time, "seconds")
                
            # Add the valid block to our list
            new_block = {
                "height": new_height,
                "prev_hash": prev_hash,
                "transactions": transaction,
                "n": n,
                "hash": current_hash
            }
            blockchain.append(new_block)
            break
        else:
            n += 1

        time.sleep(1) # Pause specifically to make output readable