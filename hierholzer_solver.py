import sys
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from collections import defaultdict
import math

# --- 1. Leitura do Grafo e Estrutura de Dados ---

def read_graph_from_file(file_path):
    """Lê um arquivo de texto e constrói o grafo usando uma lista de adjacência (dicionário)."""
    adj = defaultdict(list)
    edges = []
    
    try:
        with open(file_path, 'r') as f:
            for line in f:
                if line.startswith('#') or not line.strip():
                    continue
                try:
                    u, v = map(int, line.split())
                    adj[u].append(v)
                    adj[v].append(u)
                    edges.append((u, v))
                except ValueError:
                    pass
    except FileNotFoundError:
        print(f"Erro: Arquivo '{file_path}' não encontrado.")
        sys.exit(1)
        
    all_nodes = set()
    for u, v in edges:
        all_nodes.add(u)
        all_nodes.add(v)
        
    for node in all_nodes:
        if node not in adj:
            adj[node] = []
            
    return adj, all_nodes, edges

# --- 2. Verificação de Propriedades Eulerianas (Modificada) ---

def check_eulerian_property(adj, all_nodes):
    """
    Verifica se o grafo tem a propriedade euleriana (ciclo ou caminho).
    Retorna (tipo, nó_inicial), onde tipo é 'cycle', 'path' ou None.
    """
    odd_degree_nodes = []
    
    # 1. Verificar graus
    for node in all_nodes:
        degree = len(adj[node])
        if degree % 2 != 0:
            odd_degree_nodes.append(node)
            
    num_odd = len(odd_degree_nodes)
    
    if num_odd == 0:
        eulerian_type = 'cycle'
    elif num_odd == 2:
        eulerian_type = 'path'
    else:
        # Se houver mais de 2 nós de grau ímpar, não é euleriano nem semi-euleriano
        if num_odd > 0:
            print(f"Erro: O grafo tem {num_odd} nós de grau ímpar ({odd_degree_nodes}). Não é euleriano nem semi-euleriano.")
        return None, None

    # 2. Verificar conectividade (apenas para nós com arestas)
    non_isolated_nodes = {node for node in all_nodes if len(adj[node]) > 0}
    if not non_isolated_nodes:
        print("Aviso: Grafo vazio ou apenas com nós isolados.")
        return None, None
        
    # Encontrar um nó inicial para a verificação de conectividade
    start_node_conn = next(iter(non_isolated_nodes))
    
    visited = {start_node_conn}
    stack = [start_node_conn]
    
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in visited:
                visited.add(v)
                stack.append(v)
                
    if visited != non_isolated_nodes:
        print("Erro: O grafo não é conexo (excluindo nós isolados).")
        return None, None
        
    # 3. Determinar o nó inicial para o algoritmo de Hierholzer
    if eulerian_type == 'cycle':
        # Para ciclo, qualquer nó com arestas serve
        start_node = start_node_conn
        print(f"O grafo é Euleriano (Ciclo). Nó inicial escolhido: {start_node}")
    elif eulerian_type == 'path':
        # Para caminho, o nó inicial deve ser um dos nós de grau ímpar
        start_node = odd_degree_nodes[0]
        print(f"O grafo é Semi-Euleriano (Caminho). Nós de grau ímpar: {odd_degree_nodes}. Nó inicial escolhido: {start_node}")
        
    return eulerian_type, start_node

# --- 3. Implementação do Algoritmo de Hierholzer ---

def find_eulerian_path_or_cycle_hierholzer(adj, start_node):
    """Implementa o algoritmo de Hierholzer para encontrar um caminho ou ciclo euleriano."""
    # O algoritmo de Hierholzer funciona para ambos, desde que o nó inicial seja o correto.
    current_adj = {k: list(v) for k, v in adj.items()}
    current_path = [start_node]
    euler_path = []
    
    while current_path:
        u = current_path[-1]
        if current_adj[u]:
            # Escolhe a próxima aresta
            v = current_adj[u].pop()
            
            # Remove a aresta do lado oposto (grafo não-direcionado)
            try:
                current_adj[v].remove(u)
            except ValueError:
                # Isso pode acontecer se a aresta já foi removida por outro caminho
                # ou se o grafo não foi construído corretamente (o que não deve ocorrer aqui)
                pass 
                
            current_path.append(v)
        else:
            euler_path.append(current_path.pop())
            
    # O caminho é construído de trás para frente
    return euler_path[::-1]

# --- 4. Visualização e Animação (Sem Networkx) ---

def get_node_positions(nodes):
    """Gera posições para os nós em um círculo para visualização."""
    pos = {}
    num_nodes = len(nodes)
    center_x, center_y = 0.5, 0.5
    radius = 0.4
    
    # Ordena os nós para manter a consistência
    sorted_nodes = sorted(list(nodes))
    
    for i, node in enumerate(sorted_nodes):
        angle = 2 * math.pi * i / num_nodes
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        pos[node] = (x, y)
        
    return pos

def animate_path(all_nodes, all_edges, eulerian_path, eulerian_type):
    """Cria e salva uma animação do caminho/ciclo euleriano sem usar networkx."""
    if not eulerian_path:
        return

    fig, ax = plt.subplots(figsize=(10, 8))
    pos = get_node_positions(all_nodes)
    
    path_or_cycle = "Ciclo" if eulerian_type == 'cycle' else "Caminho"

    def update(frame):
        ax.clear()
        ax.set_title(f"{path_or_cycle} Euleriano - Passo {frame}/{len(eulerian_path) - 1}")
        ax.set_xticks([])
        ax.set_yticks([])

        # Desenha todas as arestas do grafo em cinza
        for u, v in all_edges:
            ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], 'gray', linestyle='dashed', zorder=1)

        # Desenha as arestas do caminho percorrido em vermelho
        for i in range(frame):
            u, v = eulerian_path[i], eulerian_path[i+1]
            ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], 'red', linewidth=2.5, zorder=2)

        # Desenha todos os nós
        for node, (x, y) in pos.items():
            ax.plot(x, y, 'o', markersize=15, markerfacecolor='lightblue', markeredgecolor='black', zorder=3)
            ax.text(x, y, str(node), ha='center', va='center', fontsize=10, zorder=4)

        # Destaca o nó inicial (verde) e final (azul)
        start_node = eulerian_path[0]
        end_node = eulerian_path[-1]
        
        # Nó inicial
        ax.plot(pos[start_node][0], pos[start_node][1], 'o', markersize=18, markerfacecolor='green', zorder=4)
        ax.text(pos[start_node][0], pos[start_node][1], str(start_node), ha='center', va='center', fontsize=10, zorder=5)
        
        # Nó final (se for um caminho e não um ciclo)
        if eulerian_type == 'path':
            ax.plot(pos[end_node][0], pos[end_node][1], 'o', markersize=18, markerfacecolor='blue', zorder=4)
            ax.text(pos[end_node][0], pos[end_node][1], str(end_node), ha='center', va='center', fontsize=10, zorder=5)

        # Destaca o nó atual (vermelho)
        if frame > 0:
            current_node = eulerian_path[frame]
            # Se o nó atual for o nó final e for um caminho, não sobrescreve o azul
            if eulerian_type == 'path' and current_node == end_node and frame == len(eulerian_path) - 1:
                pass
            else:
                ax.plot(pos[current_node][0], pos[current_node][1], 'o', markersize=18, markerfacecolor='red', zorder=4)
                ax.text(pos[current_node][0], pos[current_node][1], str(current_node), ha='center', va='center', fontsize=10, zorder=5)


    num_frames = len(eulerian_path) - 1
    ani = FuncAnimation(fig, update, frames=num_frames + 1, interval=1000, repeat=False)
    
    output_file = f"hierholzer_animation_{eulerian_type}.gif"
    print(f"Salvando animação em '{output_file}'...")
    try:
        # Tenta salvar como GIF
        ani.save(output_file, writer='imagemagick', fps=1, dpi=100)
        print(f"Animação salva com sucesso em '{output_file}'.")
    except Exception as e:
        print(f"Erro ao salvar a animação: {e}")
        print("Tentando salvar o estado final como PNG...")
        # Fallback para salvar o estado final
        update(num_frames)
        png_file = f"hierholzer_final_state_{eulerian_type}.png"
        plt.savefig(png_file)
        print(f"Estado final do grafo salvo em '{png_file}'.")
            
    plt.close(fig)

# --- 5. Função Principal (Modificada) ---

def main():
    # O arquivo de entrada deve ser passado como argumento de linha de comando
    if len(sys.argv) < 2:
        print("Uso: python3 eulerian_path_finder.py <caminho_para_arquivo_txt>")
        # Usando um nome de arquivo padrão para testes se nenhum for fornecido
        input_file = "satellite_graph_cycle.txt" 
        print(f"Usando arquivo padrão para teste: {input_file}")
    else:
        input_file = sys.argv[1]
    
    adj, all_nodes, all_edges = read_graph_from_file(input_file)
    
    if not all_nodes:
        print("O grafo está vazio.")
        return

    print(f"Grafo lido com {len(all_nodes)} nós e {len(all_edges)} arestas.")
    
    eulerian_type, start_node = check_eulerian_property(adj, all_nodes)
    
    if eulerian_type:
        path_or_cycle = "Ciclo" if eulerian_type == 'cycle' else "Caminho"
        print(f"\nO grafo é Semi-Euleriano ({path_or_cycle}). Encontrando o {path_or_cycle.lower()}...")
        
        eulerian_path = find_eulerian_path_or_cycle_hierholzer(adj, start_node)
        
        if eulerian_path:
            print(f"\n{path_or_cycle} Euleriano Encontrado:")
            print(" -> ".join(map(str, eulerian_path)))
            
            # Animação
            animate_path(all_nodes, all_edges, eulerian_path, eulerian_type)
        else:
            print(f"\nNão foi possível encontrar um {path_or_cycle.lower()} euleriano.")
    else:
        print("\nO grafo não possui um caminho ou ciclo euleriano.")

if __name__ == "__main__":
    main()
