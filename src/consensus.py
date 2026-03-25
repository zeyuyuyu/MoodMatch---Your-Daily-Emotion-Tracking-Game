import hashlib
from typing import Dict, List, Set
from dataclasses import dataclass
import time

@dataclass
class Vote:
    proposal_id: str
    voter_id: str 
    timestamp: float
    signature: str

class ByzantineConsensus:
    def __init__(self, node_id: str, total_nodes: int, fault_tolerance: float = 0.33):
        self.node_id = node_id
        self.total_nodes = total_nodes
        self.fault_tolerance = fault_tolerance
        self.min_votes = int((1 - fault_tolerance) * total_nodes)
        self.proposals: Dict[str, Set[Vote]] = {}
        self.decided_proposals: Set[str] = set()
    
    def propose(self, proposal_data: str) -> str:
        """Create a new proposal to be voted on"""
        proposal_id = hashlib.sha256(proposal_data.encode()).hexdigest()
        if proposal_id not in self.proposals:
            self.proposals[proposal_id] = set()
        return proposal_id

    def vote(self, proposal_id: str) -> Vote:
        """Cast a vote for a proposal"""
        if proposal_id not in self.proposals:
            raise ValueError(f"Unknown proposal {proposal_id}")
            
        vote = Vote(
            proposal_id=proposal_id,
            voter_id=self.node_id,
            timestamp=time.time(),
            signature=self._sign_vote(proposal_id)
        )
        self.proposals[proposal_id].add(vote)
        return vote

    def receive_vote(self, vote: Vote) -> bool:
        """Process received vote from another node"""
        if not self._verify_vote(vote):
            return False
            
        if vote.proposal_id not in self.proposals:
            self.proposals[vote.proposal_id] = set()
            
        self.proposals[vote.proposal_id].add(vote)
        return True

    def is_decided(self, proposal_id: str) -> bool:
        """Check if proposal has reached consensus"""
        if proposal_id not in self.proposals:
            return False
            
        if proposal_id in self.decided_proposals:
            return True
            
        votes = len(self.proposals[proposal_id])
        if votes >= self.min_votes:
            self.decided_proposals.add(proposal_id)
            return True
            
        return False

    def get_proposal_votes(self, proposal_id: str) -> List[Vote]:
        """Get all votes for a proposal"""
        if proposal_id not in self.proposals:
            return []
        return list(self.proposals[proposal_id])

    def _sign_vote(self, proposal_id: str) -> str:
        """Create cryptographic signature for vote"""
        # TODO: Implement actual cryptographic signing
        return hashlib.sha256(
            f"{proposal_id}:{self.node_id}:{time.time()}".encode()
        ).hexdigest()

    def _verify_vote(self, vote: Vote) -> bool:
        """Verify cryptographic signature of vote"""
        # TODO: Implement actual signature verification
        return True

    def cleanup_old_proposals(self, max_age: float = 3600):
        """Remove proposals older than max_age seconds"""
        current_time = time.time()
        for proposal_id in list(self.proposals.keys()):
            votes = self.proposals[proposal_id]
            if not votes:
                continue
                
            oldest_vote = min(votes, key=lambda v: v.timestamp)
            if current_time - oldest_vote.timestamp > max_age:
                del self.proposals[proposal_id]
                if proposal_id in self.decided_proposals:
                    self.decided_proposals.remove(proposal_id)