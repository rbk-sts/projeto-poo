import streamlit as st
from service import Service
from templates.fotodeperfilui import FotoDePerfilUI
import time

class PerfilAdminUI:
    def main():
            st.header("Meus Dados")
            op = Service.cliente_listar_id(st.session_state["usuario_id"])
            imagem = Service.foto_listar("cliente", op.get_id())
            if imagem: st.image(imagem, width=150)
            else: st.write("Você ainda não possui uma foto de perfil.")
    
            nome = st.text_input("Informe o novo nome", op.get_nome())
            email = st.text_input("Informe o novo e-mail", op.get_email())
            fone = st.text_input("Informe o novo fone", op.get_fone())
            senha = st.text_input("Informe a nova senha", op.get_senha(), type="password")
            FotoDePerfilUI.main("cliente", op.get_id())
            if st.button("Atualizar"):
                id = op.get_id()
                Service.cliente_atualizar(id, nome, email, fone, senha)
                st.success("Cliente atualizado com sucesso")
                time.sleep(2)
                st.rerun()
                        