import sqlite3


from KnowledgeContainer.KnowledgeContainer import KnowledgeContainer


class SQLiteContainer(KnowledgeContainer):
    def __init__(self, db_path):
        self.__db_path = db_path
        self.__conn = sqlite3.connect(self.__db_path)
        self.__cursor = self.__conn.cursor()
        self.__init_db()

    def __init_db(self):
        self.__cursor.execute("""
            CREATE TABLE IF NOT EXISTS nodes (
                id TEXT PRIMARY KEY,
                label TEXT,
                type TEXT
            )
        """)
        self.__cursor.execute("""
            CREATE TABLE IF NOT EXISTS edges (
                from_id TEXT,
                to_id TEXT,
                relation TEXT
            )
        """)
        self.__cursor.execute("CREATE INDEX IF NOT EXISTS idx_edges_from ON edges(from_id)")
        self.__cursor.execute("CREATE INDEX IF NOT EXISTS idx_edges_to ON edges(to_id)")
        self.__conn.commit()

    def add_node(self, id, label, type):
        self.__cursor.execute("""
            INSERT OR IGNORE INTO nodes (id, label, type) 
            VALUES (?, ?, ?)
        """, (id, label, type))

    def add_edge(self, parent_id, child_id, relation):
        self.__cursor.execute("""
            INSERT INTO edges (from_id, to_id, relation) 
            VALUES (?, ?, ?)
        """, (parent_id, child_id, relation))

    def has_node(self, id):
        self.__cursor.execute("SELECT 1 FROM nodes WHERE id = ? LIMIT 1", (id,))
        return self.__cursor.fetchone() is not None

    def number_of_nodes(self):
        self.__cursor.execute("SELECT COUNT(*) FROM nodes")
        return self.__cursor.fetchone()[0]

    def number_of_edges(self):
        self.__cursor.execute("SELECT COUNT(*) FROM edges")
        return self.__cursor.fetchone()[0]

    def in_edges(self, id):
        self.__cursor.execute("SELECT from_id, to_id FROM edges WHERE to_id = ?", (id,))
        return self.__cursor.fetchall()

    def out_edges(self, id):
        self.__cursor.execute("SELECT from_id, to_id FROM edges WHERE from_id = ?", (id,))
        return self.__cursor.fetchall()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.__conn.commit()
        self.__conn.close()