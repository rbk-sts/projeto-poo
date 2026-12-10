import streamlit as st
from service import Service
from templates.fotodeperfilui import FotoDePerfilUI
import time

class PerfilProfissionalUI:
    def main():
        op = Service.profissional_listar_id(st.session_state["usuario_id"])
        st.header("Meus Dados")
        imagem = Service.foto_listar("profissional", op.get_id())
        if imagem: st.image(imagem, width=150)
        else: st.write("Você ainda não possui uma foto de perfil.")

        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        especialidade = st.text_input("Informe a nova especialidade", op.get_especialidade())
        senha = st.text_input("Informe a nova senha",op.get_senha(),type="password")

        FotoDePerfilUI.main("profissional", op.get_id())
        
        if st.button("Atualizar"):
            id = op.get_id()
            Service.profissional_atualizar(id, nome, email, especialidade, senha)
            st.success("Dados atualizados com sucesso")
            time.sleep(2)
            st.rerun()