
import streamlit as st
from service import Service
import time


class AbrirContaUI:

    @staticmethod
    def main():
        st.header("Abrir Conta no Sistema")
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")

        imagem = st.file_uploader(
            "Escolha sua foto de perfil",
            type=["png", "jpg", "jpeg"]
        )

        if imagem is not None:
            st.image(imagem, width=150, caption="Prévia da foto")

        if st.button("Inserir"):
            try:
                id_cliente = Service.cliente_inserir(
                    nome, email, fone, senha
                )

                if imagem is not None:
                    Service.foto_salvar(
                        "cliente",
                        id_cliente,
                        imagem.getvalue()
                    )

                st.success("Conta criada com sucesso!")
                time.sleep(2)
                st.rerun()

            except Exception as erro:
                st.error(f"Erro ao criar conta: {erro}")
