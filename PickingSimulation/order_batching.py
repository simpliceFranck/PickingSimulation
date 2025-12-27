from typing import Dict, List

class OrderBatching:
    
    @staticmethod
    def batch_orders_greedy(orders: Dict[str,List[str]], batch_size: int) -> List[List[str]]:
        # simple greedy: by order size descending, pack until batch_size orders per picker trip
        olist = sorted(orders.items(), key=lambda kv: -len(kv[1]))
        batches = []
        current = []
        for oid, _ in olist:
            if len(current) >= batch_size:
                batches.append(current)
                current = []
            current.append(oid)
        if current:
            batches.append(current)
        return batches