from lark import Lark, Tree, Transformer, Token, Discard


from ConfigParser.ConfigParser import ConfigParser


class LarkTransformer(Transformer):
    def __init__(self, graph):
        self.__graph = graph

    def array(self, items):
        return [str(item).strip('"') for item in items]

    def assign(self, items):
        var_name = str(items[0])
        
        values = items[1] if isinstance(items[1], list) else [str(items[1]).strip('"')]
        
        return ("assign", var_name, values)

    def class_fwd(self, items):
        return Discard

    def class_def(self, items):
        class_name = str(items[0])
        class_id = f"Class_{class_name}"
        
        if not self.__graph.has_node(class_id):
            self.__graph.add_node(class_id, label=class_name, type="class")
        
        statements = items[1:]
        
        if statements and isinstance(statements[0], Token) and statements[0].type == 'CNAME':
            parent_class = str(statements[0])
            parent_class_id = f"Class_{parent_class}"
            
            if not self.__graph.has_node(parent_class_id):
                self.__graph.add_node(parent_class_id, label=parent_class, type="class")
            
            self.__graph.add_edge(class_id, parent_class_id, relation="inherits")
            statements = statements[1:]

        for stmt in statements:
            if isinstance(stmt, tuple) and stmt[0] == "assign":
                var_name, values = stmt[1], stmt[2]
                for val in values:
                    val_id = f"Entity_{var_name}_{val}"
                    if not self.__graph.has_node(val_id):
                        self.__graph.add_node(val_id, label=f"{var_name}={val}", type="property")
                    self.__graph.add_edge(class_id, val_id, relation="contains")
            
            elif isinstance(stmt, tuple) and stmt[0] == "class":
                child_class_id = stmt[1]
                self.__graph.add_edge(class_id, child_class_id, relation="contains")
        
        return ("class", class_id)

    def start(self, items):
        return Discard


class LarkParser(ConfigParser):

    ARMA3_DIAG_CONFIG_GRAMMAR = r"""
        start: statement*
        
        ?statement: class_def | class_fwd | assign
        
        class_fwd: "class" CNAME ";"
        
        class_def: "class" CNAME [":" CNAME] "{" statement* "}" ";"
        
        assign: CNAME "[]" "=" array ";"
            | CNAME "=" value ";"
            
        array: "{" [value ("," value)* [","]] "}"
            
        ?value: STRING | SIGNED_NUMBER | CNAME | array
            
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

    def __call__(self, config_path, graph):
        parser = Lark(self.ARMA3_DIAG_CONFIG_GRAMMAR, 
                        parser='lalr', 
                        transformer=LarkTransformer(graph))
        with open(config_path, "r", encoding="utf-8") as f:
            text = f.read() 
        parser.parse(text)
        del text
