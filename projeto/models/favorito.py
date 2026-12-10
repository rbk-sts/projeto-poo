class Favorito:
    def __init__(self, id, id_cliente, id_profissional):
        self.set_id(id)
        self.set_id_cliente(id_cliente)
        self.set_id_profissional(id_profissional)

    def set_id(self, id):
        if id < 0: raise ValueError("Id deve ser positivo")
        self.__id = id

    def set_id_cliente(self, id_cliente): 
        if id_cliente <= 0:
            raise ValueError("Id do cliente deve ser positivo")
        self.__id_cliente = id_cliente

    def set_id_profissional(self, id_profissional):  
        if id_profissional <= 0: raise ValueError("Id do profissional deve ser positivo")
        self.__id_profissional = id_profissional

    def get_id(self): return self.__id
    def get_id_cliente(self): return self.__id_cliente
    def get_id_profissional(self): return self.__id_profissional

    def __str__(self):
        return f"{self.__id} - Cliente: {self.__id_cliente} - Profissional: {self.__id_profissional}"

    def to_dict(self):
        return {
            "id": self.__id,
            "id_cliente": self.__id_cliente,
            "id_profissional": self.__id_profissional
        }
