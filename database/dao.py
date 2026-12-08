from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:


    @staticmethod
    def get_all_stazioni() -> dict[int, Stazione]:
        conn = DBConnect.get_connection()
        result: dict[int, Stazione] = {}
        if conn is None:
            return result

        cursor = conn.cursor(dictionary=True)
        try:
            query = "SELECT id, nome, localita, altitudine, binari, attiva FROM stazione"
            cursor.execute(query)
            for row in cursor.fetchall():
                stazione = Stazione(
                    id=row["id"],
                    nome=row["nome"],
                    localita=row["localita"],
                    altitudine=row["altitudine"],
                    binari=row["binari"],
                    attiva=row["attiva"],
                )
                result[stazione.id] = stazione
        finally:
            cursor.close()
            conn.close()

        return result

    @staticmethod
    def get_tratte_fino_anno(year: int) -> list[tuple[int, int]]:
        """Restituisce le coppie (id_stazione1, id_stazione2) con anno <= year."""
        conn = DBConnect.get_connection()
        result: list[tuple[int, int]] = []
        if conn is None:
            return result

        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT DISTINCT id_stazione1, id_stazione2
                FROM tratta
                WHERE anno <= %s
            """
            cursor.execute(query, (year,))
            for row in cursor.fetchall():
                result.append((row["id_stazione1"], row["id_stazione2"]))
        finally:
            cursor.close()
            conn.close()

        return result

