from lark import Lark, Tree
import networkx as nx

class Arma3DiagConfigLarkParser:

    ARMA3_DIAG_CONFIG_GRAMMAR = r"""
        start: statement*
        
        ?statement: class_def | class_fwd | assign
        
        class_fwd: "class" CNAME ";"
        
        class_def: "class" CNAME [":" CNAME] "{" statement* "}" ";"
        
        assign: CNAME "[]" "=" array ";"
            | CNAME "=" value ";"
            
        array: "{" [value ("," value)* [","]] "}"
            
        ?value: STRING | SIGNED_NUMBER | HEX_NUMBER | CNAME | array
        
        HEX_NUMBER: /0x[0-9a-fA-F]+/
            
        %import common.CNAME
        %import common.ESCAPED_STRING -> STRING
        %import common.SIGNED_NUMBER
        %import common.WS
        %import common.CPP_COMMENT
        %import common.C_COMMENT
        
        %ignore WS
        %ignore CPP_COMMENT
        %ignore C_COMMENT
    """

    def __init__(self, config_path: str):
        self.__config_path = config_path
        self.__parser = Lark(self.ARMA3_DIAG_CONFIG_GRAMMAR, parser='lalr')
        self.__AST_tree = None
        self.__KG = None

    def get_AST(self) -> Tree:
        if self.__AST_tree is None:
            with open(self.__config_path, "r", encoding="utf-8") as f:
                text = f.read() 
            tree = self.__parser.parse(text)
            del text
        return self.__AST_tree

    def get_KG(self) -> nx.DiGraph:
        if self.__KG is None:
            tree = self.get_AST()
            knowledge_graph = nx.DiGraph()
            self.__traverse(knowledge_graph, tree)
            self.__KG = knowledge_graph
        return self.__KG

    def __traverse(self, graph, node, parent_id=None):
        if not isinstance(node, Tree):
            return

        if node.data == 'class_def':
            class_name = str(node.children[0])
            class_id = f"Class_{class_name}"

            if not graph.has_node(class_id):
                graph.add_node(class_id, label=class_name, type="class")

            if parent_id:
                graph.add_edge(parent_id, class_id, relation="contains")

            body_start_idx = 1

            if len(node.children) > 1 and not isinstance(node.children[1], Tree):
                parent_class = str(node.children[1])
                parent_class_id = f"Class_{parent_class}"

                if not graph.has_node(parent_class_id):
                    graph.add_node(parent_class_id, label=parent_class, type="class")
                
                graph.add_edge(class_id, parent_class_id, relation="inherits")
                body_start_idx = 2

            for child in node.children[body_start_idx:]:
                self.__traverse(graph, child, class_id)

        elif node.data == 'assign':
            var_name = str(node.children[0])
            
            if len(node.children) > 1 and isinstance(node.children[1], Tree) and node.children[1].data == 'array':
                for item in node.children[1].children:
                    val = str(item).strip('"')
                    val_id = f"Entity_{val}"

                    if not graph.has_node(val_id):
                        graph.add_node(val_id, label=val, type=var_name)
                    
                    if parent_id:
                        graph.add_edge(parent_id, val_id, relation=f"connected_{var_name}")
            
            else:
                val = str(node.children[1]).strip('"')
                val_id = f"Entity_{val}"

                if not graph.has_node(val_id):
                    graph.add_node(val_id, label=val, type=var_name)
                
                if parent_id:
                    graph.add_edge(parent_id, val_id, relation=f"connected_{var_name}")

        else:
            for child in node.children:
                self.traverse(graph, child, parent_id)


if __name__ == "__main__":
    arma_mock_config_path = "data/test_config.cpp"

    parser = Arma3DiagConfigLarkParser(arma_mock_config_path)
    
    graph = parser.get_KG()
    print(f"Nodes: {graph.number_of_nodes()}, Edges: {graph.number_of_edges()}")
    
    target_mag = "Entity_45Rnd_545x39_Mag_F"
    if graph.has_node(target_mag):
        users = [edge[0] for edge in graph.in_edges(target_mag)]
        print(f"{target_mag} used by: {users}")