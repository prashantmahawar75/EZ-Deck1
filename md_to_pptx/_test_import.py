import traceback
import sys
sys.path.insert(0, ".")
try:
    from validator.pptx_validator import validate_presentation, ValidationResult
    print("Validator import succeeded!")
except Exception:
    traceback.print_exc()
    print("\n---Full---")
    import importlib
    try:
        spec = importlib.util.spec_from_file_location("pptx_validator", "validator/pptx_validator.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except Exception:
        traceback.print_exc()
