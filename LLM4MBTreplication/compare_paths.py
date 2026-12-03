import re

def parse_manual_paths(filepath):
    manual_paths = {}
    current_id = None
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            match = re.match(r'^([A-Z0-9\.]+)\s*-\s*(.+)', line)
            if match and '->' not in line:
                current_id = match.group(1).strip()
            elif '->' in line:
                clean_path = " -> ".join([p.strip() for p in line.split('->')])
                if current_id:
                    manual_paths[current_id] = clean_path
                    current_id = None
    return manual_paths

def parse_gw_paths(filepath):
    gw_paths = set()
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if '->' in line:
                clean_path = " -> ".join([p.strip() for p in line.split('->')])
                gw_paths.add(clean_path)
    return gw_paths

def main():
    manual_file = 'CoffeeMachine_Paths_Manual.txt'
    gw_file = r'REC-Claude-Sonnet-5.5-CM\CoffeeMachine_formatted.txt'
    
    manual_paths = parse_manual_paths(manual_file)
    gw_paths = parse_gw_paths(gw_file)
    
    covered_ids = []
    for m_id, m_path in manual_paths.items():
        if m_path in gw_paths:
            covered_ids.append(m_id)
            
    print(f"--- Relatório de Cobertura de Caminhos ---")
    print(f"Total de caminhos manuais analisados: {len(manual_paths)}")
    print(f"Total de caminhos únicos do GraphWalker: {len(gw_paths)}")
    print(f"Caminhos manuais cobertos ({len(covered_ids)}): {covered_ids}\n")
    
    print("Detalhe dos IDs cobertos:")
    for cid in covered_ids:
        print(f" - {cid}: {manual_paths[cid]}")

if __name__ == '__main__':
    main()
