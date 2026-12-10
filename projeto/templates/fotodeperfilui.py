import streamlit as st
from service import Service


class FotoDePerfilUI:
    @staticmethod
    def main(tipo, id_usuario):
        with st.expander("Alterar foto de perfil"):
            imagem = st.file_uploader(
                "Escolha uma nova foto",
                type=["png", "jpg", "jpeg"],
                key=f"foto_{tipo}_{id_usuario}"
            )


            if imagem is not None:
                st.image(imagem, width=150, caption="Prévia")


                if st.button("Salvar foto", key=f"salvar_{tipo}_{id_usuario}"):
                    Service.foto_salvar(
                        tipo, id_usuario, imagem.getvalue()
                    )
                    st.success("Foto atualizada!")
                    st.rerun()