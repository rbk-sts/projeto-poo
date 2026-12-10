import streamlit as st
import pandas as pd
from service import Service


class MostrarAgendaSemanaUI:


    @staticmethod
    def main():
        st.header("Agenda da Semana")


        horarios = Service.horario_mostrar_agenda_semana()


        if len(horarios) == 0:
            st.write("Nenhum horário agendado para os próximos sete dias.")
            return


        dados = []


        for obj in horarios:
            cliente = Service.cliente_listar_id(obj.get_id_cliente())
            servico = Service.servico_listar_id(obj.get_id_servico())
            profissional = Service.profissional_listar_id(
                obj.get_id_profissional()
            )


            data = Service.converter_data(obj.get_data())


            dados.append({
                "ID": obj.get_id(),
                "Data": data.strftime("%d/%m/%Y"),
                "Hora": data.strftime("%H:%M"),
                "Cliente": cliente.get_nome() if cliente else "Não informado",
                "Serviço": servico.get_descricao() if servico else "Não informado",
                "Profissional": profissional.get_nome() if profissional else "Não informado"
            })


        df = pd.DataFrame(dados)
        st.dataframe(df, hide_index=True)