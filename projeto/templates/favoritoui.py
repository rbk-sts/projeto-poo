import streamlit as st
from service import Service

class FavoritosUI:
    def main():
        st.header("❤️ Profissionais Favoritos")

        id_cliente = st.session_state["usuario_id"]

        profissionais = Service.profissional_listar()
        favoritos = Service.favorito_listar_por_cliente(id_cliente)

        ids_favoritos = [
            obj.get_id_profissional() for obj in favoritos
        ]

        tab1, tab2 = st.tabs(["Todos os profissionais", "Meus favoritos"])

        with tab1:
            if len(profissionais) == 0: st.info("Nenhum profissional cadastrado.")
            else:
                for profissional in profissionais:
                    with st.container(border=True):
                        col1, col2 = st.columns([1, 3])

                        with col1:
                            imagem = Service.foto_listar(
                                "profissional",
                                profissional.get_id()
                            )

                            if imagem:
                                st.image(imagem, width=100)
                            else:
                                st.write("Sem foto")

                        with col2:
                            st.subheader(profissional.get_nome())
                            st.write( "Especialidade:", profissional.get_especialidade() )
                            id_profissional = profissional.get_id()
                            if id_profissional in ids_favoritos:
                                if st.button( "❤️ Remover dos favoritos", key=f"remover_{id_profissional}"):
                                    Service.favorito_excluir(
                                        id_cliente,
                                        id_profissional
                                    )
                                    st.success(
                                        "Profissional removido dos favoritos!"
                                    )
                                    st.rerun()

                            else:
                                if st.button(
                                    "♡ Favoritar",
                                    key=f"favoritar_{id_profissional}"
                                ):
                                    Service.favorito_inserir(
                                        id_cliente,
                                        id_profissional
                                    )
                                    st.success(
                                        "Profissional adicionado aos favoritos!"
                                    )
                                    st.rerun()
        with tab2:
            profissionais_favoritos = [
                p for p in profissionais
                if p.get_id() in ids_favoritos
            ]

            if len(profissionais_favoritos) == 0:
                st.info("Você ainda não possui profissionais favoritos.")
            else:
                for profissional in profissionais_favoritos:
                    with st.container(border=True):
                        col1, col2 = st.columns([1, 3])
                        with col1:
                            imagem = Service.foto_listar(
                                "profissional",
                                profissional.get_id()
                            )
                            if imagem:
                                st.image(imagem, width=100)
                            else:
                                st.write("Sem foto")
                        with col2:
                            st.subheader(profissional.get_nome())
                            st.write(
                                "Especialidade:",
                                profissional.get_especialidade()
                            )
                            if st.button(
                                "💔 Remover dos favoritos",
                                key=f"desfavoritar_{profissional.get_id()}"
                            ):
                                Service.favorito_excluir(
                                    id_cliente,
                                    profissional.get_id()
                                )
                                st.success(
                                    "Profissional removido dos favoritos!"
                                )
                                st.rerun()