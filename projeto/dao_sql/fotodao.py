
from dao_sql.dao import DAO


class FotoDAO(DAO):

    @classmethod
    def inserir(cls, tipo, id_usuario, imagem):
        cls.abrir()
        sql = """
            INSERT INTO foto (tipo, id_usuario, imagem)
            VALUES (?, ?, ?)
        """
        cls.execute(sql, (tipo, id_usuario, imagem))
        cls.fechar()

    @classmethod
    def listar_id(cls, tipo, id_usuario):
        cls.abrir()
        sql = """
            SELECT imagem FROM foto
            WHERE tipo = ? AND id_usuario = ?
        """
        cursor = cls.execute(sql, (tipo, id_usuario))
        row = cursor.fetchone()
        cls.fechar()

        return row[0] if row else None

    @classmethod
    def listar_todas(cls):
        cls.abrir()
        cursor = cls.execute(
            "SELECT id, tipo, id_usuario FROM foto"
        )
        rows = cursor.fetchall()
        cls.fechar()
        return rows
    
    @classmethod
    def salvar(cls, tipo, id_usuario, imagem):
        cls.abrir()
        sql = """
            INSERT INTO foto (tipo, id_usuario, imagem)
            VALUES (?, ?, ?)
            ON CONFLICT(tipo, id_usuario)
            DO UPDATE SET imagem = excluded.imagem
        """
        cls.execute(sql, (tipo, id_usuario, imagem))
        cls.fechar()

    @classmethod
    def excluir(cls, tipo, id_usuario):
        cls.abrir()
        sql = """
            DELETE FROM foto
            WHERE tipo = ? AND id_usuario = ?
        """
        cls.execute(sql, (tipo, id_usuario))
        cls.fechar()
