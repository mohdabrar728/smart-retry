# smart-retry

Smart, policy-driven API retry framework for Python.

Production-ready retry system with:

✅ Exponential backoff  
✅ Jitter  
✅ Rate-limit awareness (`Retry-After`)  
✅ Method safety (avoid duplicate POST/DELETE)  
✅ Preset retry policies  
✅ Custom overrides  
✅ Hooks / callbacks for metrics & observability  

---

## Installation

```bash
pip install smart-retry