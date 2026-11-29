import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "core"

MODULE_METADATA = {
    "untrusted-content-boundary": {
        "priority": 100, "mandatory": True, "always_for_activated": True,
        "modes": ["build", "debug", "review", "research", "security", "design"],
        "domains": ["security", "trust"],
        "task_patterns": []
    },
    "action-firewall": {
        "priority": 100, "mandatory": True, "always_for_activated": True,
        "modes": ["build", "debug", "review", "research", "security", "design"],
        "domains": ["security", "governance"],
        "task_patterns": []
    },
    "implementation-discipline": {
        "priority": 95, "mandatory": True, "always_for_activated": True,
        "modes": ["build", "debug", "review", "research", "security", "design"],
        "domains": ["engineering", "quality"],
        "task_patterns": []
    },
    "superpowers-engineering": {
        "priority": 95, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "debug"],
        "domains": ["tdd", "debugging"],
        "task_patterns": [r"\btest\b", r"\btdd\b", r"\bdebug\b", r"\bfail\w*\b", r"\bissue\b", r"\bbug\b", r"\bworktree\b"]
    },
    "file-based-planning-and-checkpointing": {
        "priority": 90, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "design"],
        "domains": ["planning", "spec"],
        "task_patterns": [r"\bplan\b", r"\bspec\b", r"\bbreakdown\b", r"\bexecute\b", r"\bcheckpoint\b", r"\btask\b", r"\bwave\b"]
    },
    "code-simplification-and-clean-architecture": {
        "priority": 85, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "review"],
        "domains": ["refactoring", "architecture"],
        "task_patterns": [r"\brefactor\b", r"\bsimplif\w*\b", r"\bclean\b", r"\bsolid\b", r"\barchitecture\b", r"\bkarpathy\b"]
    },
    "human-in-the-loop-and-rpi": {
        "priority": 90, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "security"],
        "domains": ["governance", "security"],
        "task_patterns": [r"\bhitl\b", r"\brpi\b", r"\bapprov\w*\b", r"\bdelet\w*\b", r"\bdestruct\w*\b", r"\bdrop\b", r"\bprod\w*\b"]
    },
    "adversarial-bughunting-and-fuzzing": {
        "priority": 85, "mandatory": False, "always_for_activated": False,
        "modes": ["debug", "security", "review"],
        "domains": ["fuzzing", "debugging"],
        "task_patterns": [r"\bfuzz\w*\b", r"\bbughunt\w*\b", r"\brace\b", r"\bconcurr\w*\b", r"\bdeadlock\b", r"\bnull\b", r"\bboundary\b"]
    },
    "security-firewall": {
        "priority": 90, "mandatory": False, "always_for_activated": False,
        "modes": ["security", "review"],
        "domains": ["security"],
        "task_patterns": [r"\bsecur\w*\b", r"\bauth\b", r"\bvulnerab\w*\b", r"\bcve\b", r"\bharden\w*\b", r"\bexploit\w*\b"]
    },
    "security-audit-and-e2e-testing": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["security", "review"],
        "domains": ["security", "testing"],
        "task_patterns": [r"\baudit\b", r"\btrail of bits\b", r"\be2e\b", r"\bplaywright\b", r"\bcro\b", r"\btester\b"]
    },
    "code-review-engine": {
        "priority": 85, "mandatory": False, "always_for_activated": False,
        "modes": ["review"],
        "domains": ["review"],
        "task_patterns": [r"\breview\b", r"\bpr\b", r"\bpull request\b", r"\bcode review\b", r"\bquality gate\b"]
    },
    "verified-review-and-simplification": {
        "priority": 85, "mandatory": False, "always_for_activated": False,
        "modes": ["review", "build"],
        "domains": ["review", "verification"],
        "task_patterns": [r"\bverify\b", r"\bregression\b", r"\bpatch\b", r"\bfix\b"]
    },
    "research-core": {
        "priority": 90, "mandatory": False, "always_for_activated": False,
        "modes": ["research"],
        "domains": ["research"],
        "task_patterns": [r"\bresearch\b", r"\binvestigat\w*\b", r"\bcompare\b", r"\bexplore\b"]
    },
    "deep-and-lateral-research": {
        "priority": 90, "mandatory": False, "always_for_activated": False,
        "modes": ["research"],
        "domains": ["research"],
        "task_patterns": [r"\bdeep research\b", r"\blateral\b", r"\bdiscover\w*\b", r"\bmultichannel\b", r"\bmulti-source\b", r"\bweb\b"]
    },
    "temporal-freshness-research": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["research"],
        "domains": ["research", "freshness"],
        "task_patterns": [r"\blatest\b", r"\bcurrent\b", r"\b30[- ]days?\b", r"\brecent\b", r"\bupdate\b", r"\bnew\b"]
    },
    "backend-distributed-systems": {
        "priority": 85, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "design"],
        "domains": ["backend", "distributed"],
        "task_patterns": [r"\bbackend\b", r"\bdistributed\b", r"\bdatabase\b", r"\bpostgres\w*\b", r"\bkafka\b", r"\bqueue\b", r"\bcache\b", r"\bredis\b", r"\bmicroservice\w*\b"]
    },
    "system-design-and-architecture": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["design"],
        "domains": ["architecture"],
        "task_patterns": [r"\barchitecture\b", r"\bsystem design\b", r"\bmajor redesign\b", r"\brfc\b", r"\bscale\b"]
    },
    "fullstack-saas-and-supabase": {
        "priority": 85, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "design"],
        "domains": ["saas", "fullstack"],
        "task_patterns": [r"\bsaas\b", r"\bsupabase\b", r"\brls\b", r"\bstripe\b", r"\bnext\.?js\b", r"\bapp router\b", r"\bserver actions?\b"]
    },
    "frontend-design-and-unslop": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "design"],
        "domains": ["frontend", "ui"],
        "task_patterns": [r"\bfrontend\b", r"\bui\b", r"\bux\b", r"\bunslop\b", r"\bshadcn\b", r"\bdesign\b", r"\bcva\b", r"\btailwind\b"]
    },
    "aesthetic-web-and-motion-design": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "design"],
        "domains": ["frontend", "motion"],
        "task_patterns": [r"\baesthetic\b", r"\bmotion\b", r"\bframer\b", r"\bgsap\b", r"\bbento\b", r"\bdark mode\b", r"\banimat\w*\b", r"\blanding page\b"]
    },
    "production-ui-systems": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "design"],
        "domains": ["frontend", "accessibility"],
        "task_patterns": [r"\bproduction ui\b", r"\baccessibility\b", r"\ba11y\b", r"\bwcag\b", r"\bkeyboard navigation\b", r"\bdesign system\b"]
    },
    "design-taste-and-editorial-diagrams": {
        "priority": 75, "mandatory": False, "always_for_activated": False,
        "modes": ["design"],
        "domains": ["design", "diagrams"],
        "task_patterns": [r"\btaste\b", r"\bdiagram\b", r"\bmermaid\b", r"\bsvg\b", r"\beditorial\b", r"\bvisual\b", r"\btypography\b"]
    },
    "modern-web-platform-standards": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "design"],
        "domains": ["web", "standards"],
        "task_patterns": [r"\bmodern web\b", r"\bchrome\b", r"\bweb standard\w*\b", r"\bpopover\b", r"\bview transitions?\b", r"\bnative\b"]
    },
    "web-performance-and-engineering-standards": {
        "priority": 85, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "review", "debug"],
        "domains": ["performance"],
        "task_patterns": [r"\bperformance\b", r"\bperf\b", r"\blcp\b", r"\binp\b", r"\bcls\b", r"\bcore web vitals?\b", r"\bbudget\b"]
    },
    "webapp-validation": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "review"],
        "domains": ["testing", "validation"],
        "task_patterns": [r"\bwebapp\b", r"\be2e\b", r"\bplaywright\b", r"\bbrowser test\w*\b", r"\bvalidate\b"]
    },
    "agent-ui-protocol": {
        "priority": 75, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "design"],
        "domains": ["agent_ui"],
        "task_patterns": [r"\bag-ui\b", r"\bcanvas\b", r"\bgrid\b", r"\buniver\b", r"\bdata grid\b", r"\bstream\w*\b"]
    },
    "typescript-and-spec-engineering": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "design"],
        "domains": ["typescript", "spec"],
        "task_patterns": [r"\btypescript\b", r"\bts\b", r"\btypes?\b", r"\bgenerics?\b", r"\bspec\b", r"\bmatt pocock\b", r"\btotal typescript\b"]
    },
    "media-and-ffmpeg-engine": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["build"],
        "domains": ["multimedia"],
        "task_patterns": [r"\bffmpeg\b", r"\bvideo\b", r"\baudio\b", r"\bmedia\b", r"\btranscod\w*\b", r"\bencoding\b", r"\bstream\b"]
    },
    "reverse-engineering": {
        "priority": 85, "mandatory": False, "always_for_activated": False,
        "modes": ["debug", "research"],
        "domains": ["reverse_engineering"],
        "task_patterns": [r"\breverse engineering\b", r"\brea\b", r"\bdecompile\w*\b", r"\bdisassembl\w*\b", r"\bfrida\b", r"\bgdb\b", r"\brizin\b", r"\bcutter\b"]
    },
    "prompt-enhancement": {
        "priority": 85, "mandatory": False, "always_for_activated": False,
        "modes": ["design"],
        "domains": ["prompting"],
        "task_patterns": [r"\bprompt\b", r"\benhance\b", r"\bmeta[- ]prompt\b", r"\bprompt engineering\b", r"\bprompt builder\b"]
    },
    "semantic-intent-resolution": {
        "priority": 90, "mandatory": True, "always_for_activated": True,
        "modes": ["build", "debug", "review", "research", "security", "design"],
        "domains": ["routing", "intent"],
        "task_patterns": []
    },
    "code-integration": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["build"],
        "domains": ["git", "integration"],
        "task_patterns": [r"\bintegrat\w*\b", r"\bmerge\b", r"\bcommit\b", r"\bgit\b", r"\bpr\b"]
    },
    "performance-and-reliability": {
        "priority": 80, "mandatory": False, "always_for_activated": False,
        "modes": ["build", "debug"],
        "domains": ["reliability"],
        "task_patterns": [r"\breliab\w*\b", r"\bslo\b", r"\bsla\b", r"\blatency\b", r"\bthroughput\b", r"\bprofil\w*\b"]
    },
    "token-efficiency-and-conciseness": {
        "priority": 90, "mandatory": True, "always_for_activated": True,
        "modes": ["build", "debug", "review", "research", "security", "design"],
        "domains": ["token_efficiency"],
        "task_patterns": []
    },
    "autonomous-ratchet": {
        "priority": 75, "mandatory": False, "always_for_activated": False,
        "modes": ["build"],
        "domains": ["ratchet"],
        "task_patterns": [r"\bratchet\b", r"\boptimiz\w*\b", r"\bautonomous\b", r"\bloop\b"]
    },
    "owner-engineering-profile": {
        "priority": 75, "mandatory": False, "always_for_activated": False,
        "modes": ["build"],
        "domains": ["owner_profile"],
        "task_patterns": [r"\bowner\b", r"\bprofile\b", r"\bconventions?\b"]
    }
}

def sync():
    catalog_modules = []
    policies_overrides = {}
    
    for md_file in sorted(CORE.glob("*.md")):
        mid = md_file.stem
        content = md_file.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(.+)$", content, re.M)
        title = title_match.group(1).strip() if title_match else mid.replace("-", " ").title()
        tokens = len(content.encode("utf-8")) // 4
        
        meta = MODULE_METADATA.get(mid, {
            "priority": 70,
            "mandatory": False,
            "always_for_activated": False,
            "modes": ["build", "debug", "review", "research", "design"],
            "domains": ["general"],
            "task_patterns": []
        })
        
        catalog_entry = {
            "id": mid,
            "path": f"core/{md_file.name}",
            "title": title,
            "priority": meta["priority"],
            "mandatory": meta["mandatory"],
            "always_for_activated": meta["always_for_activated"],
            "modes": meta["modes"],
            "depths": ["quick", "standard", "deep", "exhaustive"],
            "task_patterns": meta["task_patterns"],
            "domains": meta["domains"],
            "required_capabilities": [],
            "optional_capabilities": [],
            "required_provider": None,
            "project_policy": None,
            "estimated_context_tokens": tokens,
            "estimate_method": "utf8_bytes_div_4"
        }
        catalog_modules.append(catalog_entry)
        
        # Policy entry
        policy_entry = {
            "priority": meta["priority"],
            "depths": ["quick", "standard", "deep", "exhaustive"],
            "domains": meta["domains"]
        }
        if meta["mandatory"]:
            policy_entry["mandatory"] = True
        if meta["always_for_activated"]:
            policy_entry["always_for_activated"] = True
        if meta["modes"]:
            policy_entry["modes"] = meta["modes"]
        if meta["task_patterns"]:
            policy_entry["task_patterns"] = meta["task_patterns"]
            
        policies_overrides[f"core/{md_file.name}"] = policy_entry
        
    catalog_data = {
        "schema_version": 1,
        "generated_by": "scripts/sync_module_catalog.py",
        "modules": catalog_modules
    }
    
    policies_data = {
        "schema_version": 1,
        "overrides": policies_overrides
    }
    
    (ROOT / "runtime" / "module_catalog.json").write_text(json.dumps(catalog_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "runtime" / "module_policies.json").write_text(json.dumps(policies_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Successfully synchronized {len(catalog_modules)} core modules in catalog and policies.")

if __name__ == "__main__":
    sync()
