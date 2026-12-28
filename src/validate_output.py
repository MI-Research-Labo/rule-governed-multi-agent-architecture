import json
import sys
from pathlib import Path




def validate_text(text: str, forbidden_terms: list[str]) -> list[str]:
    return [term for term in forbidden_terms if term.lower() in text.lower()]




def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    rules_path = repo_root / "rules" / "traffic_rules_v1.json"
    rules = json.loads(rules_path.read_text(encoding="utf-8"))
    forbidden = rules["promotion_policy"]["forbidden_terms"]


    targets = [
        repo_root / "README.md",
        repo_root / "CITATION.cff",
        repo_root / ".zenodo.json",
    ]
    violations_found = False


    for target in targets:
        if not target.exists():
            continue
        hits = validate_text(target.read_text(encoding="utf-8"), forbidden)
        print(f"{target.relative_to(repo_root)} -> Violations: {hits}")
        if hits:
            violations_found = True


    return 1 if violations_found else 0




if __name__ == "__main__":
    sys.exit(main())
