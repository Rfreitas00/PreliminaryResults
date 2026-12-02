import os
import subprocess
import re
import shutil

def setup_directory(base_dir):
    """Cria a estrutura de pastas necessária se não existirem."""
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)
    print(f"Diretório de trabalho configurado em: '{base_dir}/'")

def parse_manual_paths(filepath):
    """Lê o ficheiro de cenários manuais e mapeia ID -> Caminho."""
    manual_paths = {}
    current_id = None
    if not os.path.exists(filepath):
        print(f"[Aviso] Ficheiro de cenários manuais '{filepath}' não encontrado.")
        return manual_paths
        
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

def parse_gw_trace(raw_filepath, formatted_filepath):

    current_path = []
    formatted_paths = set()
    
    try:
        with open(raw_filepath, 'r', encoding='utf-16') as infile:
            lines = infile.readlines()
    except UnicodeError:
        with open(raw_filepath, 'r', encoding='utf-8') as infile:
            lines = infile.readlines()

    with open(formatted_filepath, 'w', encoding='utf-8') as outfile:
        for line in lines:
            cleaned_line = line.replace('{"currentElementName":"', "").replace('"}', "").strip()
            if not cleaned_line:
                continue
                
            if cleaned_line == "v_NoCoffee":
                current_path.append(cleaned_line)
                if len(current_path) > 1:
                    formatted_path = " -> ".join(current_path)
                    formatted_paths.add(formatted_path)
                    outfile.write(formatted_path + "\n\n")
                current_path = [cleaned_line]
            else:
                current_path.append(cleaned_line)
                
    return formatted_paths

def main():
    OUTPUT_DIR = "gw_execution_results_140.4"     
    MANUAL_FILE = "CoffeeMachine_Paths_Manual.txt" 
    MODEL_FILE = "CoffeeMachine.json"      
    GW_STOP_CONDITION = "random(edge_coverage(100))" 
    
    MAX_ITERATIONS = 140

    setup_directory(OUTPUT_DIR)
    manual_paths = parse_manual_paths(MANUAL_FILE)
    
    if not manual_paths:
        print("Erro: Nenhum caminho manual carregado. Verifica o caminho do ficheiro.")
        return

    covered_ids = {m_id: None for m_id in manual_paths}
    all_gw_paths = set()
    
    print(f"\n[Início] A procurar cobertura para {len(manual_paths)} cenários manuais...")
    print(f"Critério GW: {GW_STOP_CONDITION}\n")

    iteration = 0
    while iteration < MAX_ITERATIONS:
        iteration += 1
        raw_trace_name = os.path.join(OUTPUT_DIR, f"CoffeeMachineTestTrace{iteration}.txt")
        formatted_trace_name = os.path.join(OUTPUT_DIR, f"CoffeeMachineTestTrace{iteration}_formatted.txt")
    
        gw_command = f'graphwalker offline -m {MODEL_FILE} "{GW_STOP_CONDITION}" > "{raw_trace_name}"'
        print(f"--- Iteração {iteration}: A executar GraphWalker ---")
        
        try:
            result = subprocess.run(gw_command, shell=True, check=True, capture_output=True, text=True)
        except subprocess.CalledProcessError as e:
            print(f"[Erro] Falha ao executar o GraphWalker na iteração {iteration}:")
            print(e.stderr)
            break
            
        trace_paths = parse_gw_trace(raw_trace_name, formatted_trace_name)
        all_gw_paths.update(trace_paths)
        
        new_covers_in_this_run = 0
        for m_id, m_path in manual_paths.items():
            if covered_ids[m_id] is None and m_path in all_gw_paths:
                covered_ids[m_id] = iteration
                new_covers_in_this_run += 1
                
        total_covered = sum(1 for v in covered_ids.values() if v is not None)
        print(f" -> Caminhos únicos acumulados até agora: {len(all_gw_paths)}")
        print(f" -> Cobertura manual atingida: {total_covered} / {len(manual_paths)}")
        
        if total_covered == len(manual_paths):
            print(f"\n[Sucesso] Todos os {len(manual_paths)} cenários manuais foram cobertos ao fim de {iteration} iterações!")
            break
    else:
        print(f"\n[Aviso] Atingido o limite máximo de {MAX_ITERATIONS} iterações sem atingir 100% de cobertura.")

    total_covered = sum(1 for v in covered_ids.values() if v is not None)
    total_manual = len(manual_paths)
    final_percentage = (total_covered / total_manual) * 100

    report_path = os.path.join(OUTPUT_DIR, "coverage_report.txt")
    with open(report_path, 'w', encoding='utf-8') as rep:

        
        rep.write("=== RELATÓRIO FINAL DE COBERTURA GW ===\n")
        rep.write(f"Total de iterações executadas: {iteration}\n")
        rep.write(f"Comando GW utilizado: {GW_STOP_CONDITION}\n")
        rep.write(f"Cenários Cobertos: {sum(1 for v in covered_ids.values() if v is not None)} / {len(manual_paths)}\n\n")
        print(f"Percentagem de cobertura: {final_percentage:.2f}%")
        
        rep.write("Detalhe por ID manual:\n")
        for m_id, iter_num in covered_ids.items():
            status = f"Coberto na iteração {iter_num}" if iter_num is not None else "NÃO COBERTO"
            rep.write(f" - {m_id}: {status}\n")

    
    print(f"\nRelatório detalhado gerado com sucesso em: '{report_path}'")

if __name__ == '__main__':
    main()