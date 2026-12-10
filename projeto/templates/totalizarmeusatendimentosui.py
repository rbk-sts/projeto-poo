import streamlit as st
import pandas as pd
from service import Service


class TotalizarMeusAtendimentosUI:


    @staticmethod
    def main():
        st.header("Totalizar Meus Atendimentos")


        data_inicio = st.date_input(
            "Data inicial",
            key="data_inicio_meus_atendimentos"
        )


        data_fim = st.date_input(
            "Data final",
            key="data_fim_meus_atendimentos"
        )


        if data_inicio > data_fim:
            st.error("A data inicial não pode ser maior que a data final.")
            return


        if st.button("Consultar", key="consultar_meus_atendimentos"):
            id_profissional = st.session_state["usuario_id"]


            dados = Service.totalizar_meus_atendimentos(
                id_profissional, data_inicio, data_fim
            )


            if len(dados) == 0:
                st.write("Nenhum atendimento encontrado nesse período.")
            else:
                df = pd.DataFrame(dados)


                st.subheader("Tabela de serviços realizados")
                st.dataframe(df, hide_index=True)


                st.subheader("Gráfico de serviços realizados")
                st.bar_chart(
                    df.set_index("Serviço")["Total de vezes realizado"]
                )