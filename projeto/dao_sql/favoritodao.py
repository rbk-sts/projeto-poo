from dao_sql.dao import DAO
from models.favorito import Favorito


class FavoritoDAO(DAO):

    @classmethod
    def inserir(cls, obj):
        cls.abrir()
        sql = """
            INSERT INTO favorito (id_cliente, id_profissional)
            VALUES (?, ?)
        """
        cursor = cls.execute(
            sql,
            (obj.get_id_cliente(), obj.get_id_profissional())
        )
        id_favorito = cursor.lastrowid
        cls.fechar()
        return  id_favorito

    @classmethod
    def listar_por_cliente(cls, id_cliente):
        cls.abrir()
        sql = """
            SELECT * FROM favorito
            WHERE id_cliente = ?
        """
        cursor = cls.execute(sql, (id_cliente,))
        rows =cursor.fetchall()

        objs = [
            Favorito(id, id_cliente, id_profissional)
            for (id, id_cliente, id_profissional) in rows
        ]

        cls.fechar()
        return objs

    @classmethod
    def listar(cls):
        cls.abrir()
        sql = "SELECT * FROM favorito"
        cursor = cls.execute(sql)
        rows = cursor.fetchall()

        objs = [
            Favorito(id, id_cliente, id_profissional)
            for (id, id_cliente, id_profissional) in rows]

        cls.fechar()
        return objs

    @classmethod
    def existe(cls, id_cliente, id_profissional):
        cls.abrir()
        sql = """
            SELECT id FROM favorito
            WHERE id_cliente = ? AND id_profissional = ?
        """
        cursor = cls.execute(sql, (id_cliente, id_profissional))
        row = cursor.fetchone()
        cls.fechar()
        return row is not None

    @classmethod
    def excluir(cls, id_cliente, id_profissional):
        cls.abrir()
        sql = """
            DELETE FROM favorito
            WHERE id_cliente = ? AND id_profissional = ?
        """
        cls.execute(sql, (id_cliente, id_profissional))
        cls.fechar()
