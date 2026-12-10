import streamlit as st
import pandas as pd
from service import Service


class TotalizarAtendimentosProfissionaisUI:


    @staticmethod
    def main():
        st.header("Totalizar Atendimentos dos Profissionais")


        data_inicio = st.date_input(
            "Data inicial",
            key="data_inicio_profissionais"
        )


        data_fim = st.date_input(
            "Data final",
            key="data_fim_profissionais"
        )


        if data_inicio > data_fim:
            st.error("A data inicial não pode ser maior que a data final.")
            return


        if st.button("Consultar", key="consultar_profissionais"):
            dados = Service.totalizar_atendimentos_profissionais(
                data_inicio, data_fim
            )


            if len(dados) == 0:
                st.write("Nenhum profissional cadastrado.")
            else:
                df = pd.DataFrame(dados)


                st.subheader("Tabela de atendimentos")
                st.dataframe(df, hide_index=True)


                st.subheader("Gráfico de atendimentos")
                st.bar_chart(
                    df.set_index("Profissional")["Total de atendimentos"]
                )