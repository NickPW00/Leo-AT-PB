<<<<<<< HEAD
from Sist_Vigi_Digital.bloom_filter import BloomFilter
=======
from bloom_filter import BloomFilter
>>>>>>> 14b77dd421a6ce51b6f1e078bf6ca1510778d724
import sqlite3
import time

class Repositorio():
    def __init__(self, caminho="historico.db"):
        self.conn = sqlite3.connect(caminho)
        self._criar_table()

    def _criar_table(self):
        with self.conn:
            self.conn.execute("""
                    CREATE TABLE IF NOT EXISTS registros(
                        id                  INTEGER PRIMARY KEY AUTOINCREMENT,
                        item_monitorado     TEXT NOT NULL UNIQUE
                    )
                """)

    def inserir_lote(self, itens):
        with self.conn:
            self.conn.executemany("INSERT OR IGNORE INTO registros (item_monitorado) VALUES (?)", ((c,) for c in itens))


    def inserir_item(self, item):
        with self.conn:
            self.conn.execute("INSERT OR IGNORE INTO registros (item_monitorado) VALUES (?)", (item,))


    def limpar_tabela(self):
        with self.conn:
            self.conn.execute("DELETE FROM registros")
            self.conn.execute("DELETE FROM sqlite_sequence WHERE name = 'registros'") # Limpa sequencia


    def consulta(self, item):
        return self.conn.execute(
            "SELECT 1 FROM registros WHERE item_monitorado = ? LIMIT 1", (item,)
        ).fetchone() is not None


    def fechar(self):
        self.conn.close()


class Sist_Vigilancia_Digital():
    def __init__(self, n, p, caminho="historico.db"):
        self.bf = BloomFilter.via_itens_probabilidade(n, p)
        self.repo = Repositorio(caminho)
        self.tempo_registro = 0
        self.tempo_consultas = 0
        self.quant_consultas = 0
        self.quant_dispensadas = 0
        self.quant_verific_definitivas = 0
        self.quant_alarmes_falsos = 0


    def carregarRegistrosHistoricos(self, caminho):
        self.repo.limpar_tabela()
        inicio = time.perf_counter()
        registros = []
        with open(caminho, encoding="utf-8") as arquivo:
            for linha in arquivo:
                item = linha.strip()
                if item:
                    self.bf.adicionarItem(item)
                    registros.append(item)
                    if len(registros) >= 50000:
                        self.repo.inserir_lote(registros)
                        registros.clear()
        if registros:
            self.repo.inserir_lote(registros)
        self.tempo_registro = time.perf_counter() - inicio


    def consultaIndividual(self, item):
        self.quant_consultas += 1
        resultado_preliminar = self.bf.contemItem(item)

        consulta_preliminar = "DEFINITIVAMENTE_DESCONHECIDO"
        consulta_banco = "DISPENSADA"
        
        self.quant_dispensadas += 0 if resultado_preliminar else 1

        if resultado_preliminar: # Só consulta banco se resultado preliminar vier True
            self.quant_verific_definitivas += 1
            is_item_no_historico = self.repo.consulta(item)

            consulta_preliminar = "POSSIVELMENTE_CONHECIDO"

            self.quant_alarmes_falsos += 0 if is_item_no_historico else 1
            consulta_banco = "ENCONTRADO" if is_item_no_historico else "NAO_ENCONTRADO"

        resultado_consulta = [item, consulta_preliminar, consulta_banco]

        return resultado_consulta


    def consultaEmLotes(self, caminho_consultas, caminho_saida):
        inicio = time.perf_counter()
        with open(caminho_consultas, encoding="utf-8") as entrada, open(caminho_saida, "w", encoding="utf-8") as saida:
            for linha in entrada:
                item = linha.strip()
                if item:
                    item, preliminar, definitiva = self.consultaIndividual(item)
                    saida.write(f"{item}\nClassificação: {preliminar}\nVerificação definitiva: {definitiva}\n\n")
        self.tempo_consultas = time.perf_counter() - inicio


    def medicao_desempenho(self):
        memoria_bytes = len(self.bf.bit_map)
        desconhecidos = self.quant_dispensadas + self.quant_alarmes_falsos
        taxa_alarme_falso = (self.quant_alarmes_falsos/desconhecidos) if desconhecidos else 0

        texto = (
<<<<<<< HEAD
            f"Parametros: m = {self.bf.tamanho_bits_m} bits, k = {self.bf.num_hashes_k}\n"
            f"Memória ocupada pela estrutura de verificação preliminar: {memoria_bytes / 1024**2:.2f} MB\n"
            f"Tempo para processar os registros históricos: {self.tempo_registro:.2f} seg.\n"
            f"Tempo das {self.quant_consultas} consultas: {self.tempo_consultas:.2f} seg.\n"
            f"Consultas dispensadas: {self.quant_dispensadas}\n"
            f"Verificações definitivas realizadas: {self.quant_verific_definitivas}\n"
            f"Alarmes falsos: {self.quant_alarmes_falsos}\n"
            f"Taxa observada de alarmes falsos: {taxa_alarme_falso:.4%}\n"
        )

        print(texto)
        return texto
=======
        f"Parametros: m = {self.bf.tamanho_bits_m} bits, k = {self.bf.num_hashes_k}\n"
        f"Memória ocupada pela estrutura de verificação preliminar: {memoria_bytes / 1024**2:.2f} MB\n"
        f"Tempo para processar os registros históricos: {self.tempo_registro:.2f} seg.\n"
        f"Tempo das {self.quant_consultas} consultas: {self.tempo_consultas:.2f} seg.\n"
        f"Consultas dispensadas: {self.quant_dispensadas}\n"
        f"Verificações definitivas realizadas: {self.quant_verific_definitivas}\n"
        f"Alarmes falsos: {self.quant_alarmes_falsos}\n"
        f"Taxa observada de alarmes falsos: {taxa_alarme_falso:.4%}\n"
        )

        print(texto)
        return texto
>>>>>>> 14b77dd421a6ce51b6f1e078bf6ca1510778d724
