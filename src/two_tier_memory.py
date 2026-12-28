from dataclasses import dataclass, field
from typing import Dict, List




@dataclass
class TwoTierMemoryStore:
    canonical_version: str = "v1.1"
    external_canonical_db: Dict[str, dict] = field(default_factory=dict)
    internal_working_db: Dict[str, dict] = field(default_factory=dict)
    audit_log: List[str] = field(default_factory=list)


    def write_working(self, key: str, payload: dict, agent: str) -> None:
        self.internal_working_db[key] = {
            "payload": payload,
            "author": agent,
            "status": "draft",
        }
        self.audit_log.append(f"DRAFT:{agent}:{key}")


    def promote_to_canonical(
        self,
        key: str,
        spec_version: str,
        audit_approved: bool,
        auditor: str = "audit_agent",
    ) -> bool:
        if spec_version != self.canonical_version:
            self.audit_log.append(f"REJECT_VERSION:{key}:{spec_version}")
            return False
        if not audit_approved:
            self.audit_log.append(f"REJECT_AUDIT:{key}")
            return False
        record = self.internal_working_db.get(key)
        if not record:
            self.audit_log.append(f"MISSING_KEY:{key}")
            return False


        self.external_canonical_db[key] = {
            "payload": record["payload"],
            "version": self.canonical_version,
            "promoted_by": auditor,
        }
        self.audit_log.append(f"PROMOTED:{auditor}:{key}")
        return True




if __name__ == "__main__":
    store = TwoTierMemoryStore()
    store.write_working("arch_summary", {"tiers": 2, "rule_layer": "RGMA"}, "paper_agent")
    ok = store.promote_to_canonical("arch_summary", spec_version="v1.1", audit_approved=True)
    assert ok, "Expected promotion to succeed for matching version and audit approval"
    print("Promoted:", ok)
    print("External Canonical DB:", store.external_canonical_db)
    print("Audit Log:", store.audit_log)
