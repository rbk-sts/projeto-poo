from models.cliente import Cliente
from dao_sql.clientedao import ClienteDAO
from models.servico import Servico
from dao_sql.servicodao import ServicoDAO
from models.horario import Horario
from dao_sql.horariodao import HorarioDAO
from models.atendimento import Atendimento
from dao_sql.atendimentodao import AtendimentoDAO
from models.profissional import Profissional
from dao_sql.profissionaldao import ProfissionalDAO
from dao_sql.fotodao import FotoDAO
from datetime import datetime, timedelta
from models.favorito import Favorito
from dao_sql.favoritodao import FavoritoDAO

class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        obj = Cliente(0, nome, email, fone, senha)
        return ClienteDAO().inserir(obj)
    @staticmethod
    def cliente_listar():
        r = ClienteDAO().listar()
        r.sort(key = lambda obj : obj.get_nome().casefold())
        return r
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        obj = Cliente(id, nome, email, fone, senha)
        ClienteDAO().atualizar(obj)
    @staticmethod
    def cliente_excluir(id):
        ClienteDAO().excluir(id)
    @staticmethod
    def cliente_criar_admin():
        for c in Service.cliente_listar():
            if c.get_email() == "admin": return
        Service.cliente_inserir("admin", "admin", "fone", "1234")
    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome()}
        return None        


    @staticmethod
    def servico_inserir(descricao, valor):
        obj = Servico(0, descricao, valor)
        ServicoDAO().inserir(obj)
    @staticmethod
    def servico_listar():
        r = ServicoDAO().listar()
        r.sort(key = lambda obj : obj.get_descricao().casefold())
        return r
    @staticmethod
    def servico_listar_id(id):
        return ServicoDAO().listar_id(id)
    @staticmethod
    def servico_atualizar(id, descricao, valor):
        obj = Servico(id, descricao, valor)
        ServicoDAO().atualizar(obj)
    @staticmethod
    def servico_excluir(id):
        ServicoDAO().excluir(id)

    @staticmethod
    def foto_salvar(tipo, id_usuario, imagem):
        FotoDAO.salvar(tipo, id_usuario, imagem)
    @staticmethod
    def foto_listar(tipo, id_usuario):
        return FotoDAO.listar_id(tipo, id_usuario)
    @staticmethod
    def foto_excluir(tipo, id_usuario):
        FotoDAO.excluir(tipo, id_usuario)

    @staticmethod
    def horario_inserir(data, confirmado, id_cliente, id_servico, id_profissional):
        c = Horario(0, data)
        c.set_confirmado(confirmado)
        c.set_id_cliente(id_cliente)
        c.set_id_servico(id_servico)
        c.set_id_profissional(id_profissional)
        HorarioDAO().inserir(c)
    @staticmethod
    def horario_listar(): # select com order by
        r = HorarioDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r
    @staticmethod
    def horario_listar_id(id): 
        return HorarioDAO().listar_id(id)
    @staticmethod
    def horario_atualizar(id, data, confirmado, id_cliente, id_servico, id_profissional):
        c = Horario(id, data)
        c.set_confirmado(confirmado)
        c.set_id_cliente(id_cliente)
        c.set_id_servico(id_servico)
        c.set_id_profissional(id_profissional)
        HorarioDAO().atualizar(c)
    @staticmethod
    def horario_excluir(id):
        HorarioDAO().excluir(id)
    @staticmethod
    def horario_listar_disponiveis(id_profissional):
        r = []
        agora = datetime.now()
        for h in Service.horario_listar():
            if h.get_data() >= agora and h.get_confirmado() == False \
            and h.get_id_cliente() == None and h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r
    @staticmethod
    def horario_abrir_agenda(data, hora_inicio, hora_fim, intervalo, id_profissional):
        data_inicio = datetime.strptime(data + " " + hora_inicio, "%d/%m/%Y %H:%M")
        data_fim = datetime.strptime(data + " " + hora_fim, "%d/%m/%Y %H:%M")
        delta = timedelta(minutes = intervalo)
        x = data_inicio
        while x <= data_fim:
            # insira um horário
            Service.horario_inserir(x, False, None, None, id_profissional)
            # vá para o próximo horário
            x = x + delta
    @staticmethod
    def horario_visualizar_minha_agenda(id_profissional):
        r = []
        for h in Service.horario_listar():
            if h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r
    @staticmethod
    def horario_visualizar_meus_servicos(id_cliente):  # select com where
        r = []
        for h in Service.horario_listar():
            if h.get_id_cliente() == id_cliente:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r
    @staticmethod
    def horario_confirmar_servico(id_profissional):
        r = []
        for h in Service.horario_listar():
            if h.get_confirmado() == False \
            and h.get_id_cliente() != None and h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r

    @staticmethod
    def atendimento_inserir(data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario):
        obj = Atendimento(0, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario)
        AtendimentoDAO().inserir(obj)
    @staticmethod
    def atendimento_listar():
        r = AtendimentoDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r
    @staticmethod
    def atendimento_listar_id(id):
        return AtendimentoDAO().listar_id(id)
    @staticmethod
    def atendimento_atualizar(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario):
        obj = Atendimento(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario)
        AtendimentoDAO().atualizar(obj)
    @staticmethod
    def atendimento_excluir(id):
        AtendimentoDAO().excluir(id)


    @staticmethod
    def profissional_inserir(nome, email, especialidade, senha):
        obj = Profissional(0, nome, email, especialidade, senha)
        return ProfissionalDAO().inserir(obj)
    @staticmethod
    def profissional_listar():
        r = ProfissionalDAO().listar()
        r.sort(key = lambda obj : obj.get_nome().casefold())
        return r
    @staticmethod
    def profissional_listar_id(id):
        return ProfissionalDAO().listar_id(id)
    @staticmethod
    def profissional_atualizar(id, nome, email, especialidade, senha):
        obj = Profissional(id, nome, email, especialidade, senha)
        ProfissionalDAO().atualizar(obj)
    @staticmethod
    def profissional_excluir(id):
        ProfissionalDAO().excluir(id)
    @staticmethod
    def profissional_autenticar(email, senha):
        for c in Service.profissional_listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome()}
        return None        

    @staticmethod
    def converter_data(data):
        if isinstance(data, str):
            try: return datetime.strptime(data, "%Y-%m-%d %H:%M:%S")
            except ValueError: return datetime.strptime(data, "%d/%m/%Y %H:%M")
        return data


    @staticmethod
    def totalizar_atendimentos_profissionais(data_inicio, data_fim):
        atendimentos = Service.atendimento_listar()
        horarios = Service.horario_listar()
        profissionais = Service.profissional_listar()
        horarios_dict = {h.get_id(): h for h in horarios}
        totais = {
            p.get_id(): {
                "Profissional": p.get_nome(),
                "Total de atendimentos": 0
            }
            for p in profissionais
        }


        for atendimento in atendimentos:
            data = Service.converter_data(atendimento.get_data())


            if not (data_inicio <= data.date() <= data_fim):
                continue


            horario = horarios_dict.get(
                atendimento.get_id_horario()
            )


            if horario is None:
                continue


            id_profissional = horario.get_id_profissional()


            if id_profissional in totais:
                totais[id_profissional]["Total de atendimentos"] += 1


        return list(totais.values())


    @staticmethod
    def totalizar_meus_atendimentos(id_profissional, data_inicio, data_fim):
        atendimentos = Service.atendimento_listar()
        horarios = Service.horario_listar()
        servicos = Service.servico_listar()


        horarios_dict = {h.get_id(): h for h in horarios}
        servicos_dict = {s.get_id(): s for s in servicos}


        totais = {}


        for atendimento in atendimentos:
            data = Service.converter_data(atendimento.get_data())


            if not (data_inicio <= data.date() <= data_fim):
                continue


            horario = horarios_dict.get(
                atendimento.get_id_horario()
            )


            if horario is None:
                continue


            if horario.get_id_profissional() != id_profissional:
                continue


            servico = servicos_dict.get(horario.get_id_servico())


            if servico is None:
                continue


            descricao = servico.get_descricao()


            if descricao not in totais:
                totais[descricao] = 0


            totais[descricao] += 1


        return [
            {
                "Serviço": descricao,
                "Total de vezes realizado": quantidade
            }
            for descricao, quantidade in totais.items()
        ]


    @staticmethod
    def horario_mostrar_agenda_semana():
        agora = datetime.now()


        inicio = agora.replace(
            hour=0,
            minute=0,
            second=0,
            microsecond=0
        )


        fim = inicio + timedelta(days=7)


        horarios = Service.horario_listar()
        resultado = []


        for horario in horarios:
            data = Service.converter_data(horario.get_data())


            if inicio <= data < fim and horario.get_id_cliente() is not None:
                resultado.append(horario)


        resultado.sort(
            key=lambda h: Service.converter_data(h.get_data())
        )


        return resultado


    @staticmethod
    def favorito_inserir(id_cliente, id_profissional):
        if FavoritoDAO.existe(id_cliente, id_profissional):
            return False

        obj = Favorito(0, id_cliente, id_profissional)
        FavoritoDAO.inserir(obj)
        return True

    @staticmethod
    def favorito_listar_por_cliente(id_cliente):
        return FavoritoDAO.listar_por_cliente(id_cliente)

    @staticmethod
    def favorito_excluir(id_cliente, id_profissional):
        FavoritoDAO.excluir(id_cliente, id_profissional)