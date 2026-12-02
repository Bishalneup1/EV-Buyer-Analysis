"""Final verification of notebook."""
import json

nb_path = r'c:\Users\durga prasad neupane\OneDrive\Desktop\improvement\EV_Buyer_Analysis.ipynb'

with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

code_cells = [c for c in nb['cells'] if c['cell_type'] == 'code']
errors = [c for c in code_cells if any(o.get('output_type') == 'error' for o in c.get('outputs', []))]
plots = sum(1 for c in code_cells for o in c.get('outputs', []) 
            if 'image/png' in o.get('data', {}))

print(f"Code cells: {len(code_cells)}")
print(f"All executed: {all(c.get('execution_count') is not None for c in code_cells)}")
print(f"Errors: {len(errors)}")
print(f"Plots embedded: {plots}")
print(f"File size: {len(json.dumps(nb)):,} bytes")
print("\nStatus: COMPLETE!" if len(errors) == 0 else "\nStatus: HAS ERRORS")
