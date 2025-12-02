import hashlib
import datetime

class Block:
    def __init__(self, index, vote_data, previous_hash):
        self.index = index
        self.vote_data = vote_data
        self.timestamp = str(datetime.datetime.now())
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        value = str(self.index) + self.vote_data + self.timestamp + self.previous_hash
        return hashlib.sha256(value.encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis()]

    def create_genesis(self):
        return Block(0, "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_vote(self, vote_data):
        latest = self.get_latest_block()
        new_block = Block(len(self.chain), vote_data, latest.hash)
        self.chain.append(new_block)

    def is_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                return False

            if current.previous_hash != previous.hash:
                return False
        
        return True
