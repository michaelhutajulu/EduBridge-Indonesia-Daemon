"""Streamlit entry point. The iframe contains only bundled and audited inputs."""
import streamlit as st
from src.ui.build import build,signature
st.set_page_config(page_title='EduBridge Indonesia',page_icon='📖',layout='wide',initial_sidebar_state='collapsed')
st.html("""<style>
[data-testid=stHeader], [data-testid=stToolbar], [data-testid=stDecoration] {display:none!important}
[data-testid=stMainBlockContainer]{max-width:100%!important;padding:0!important;margin:0!important}
[data-testid=stMainBlockContainer] [data-testid=stVerticalBlock]{gap:0!important}
iframe[title="EduBridge Indonesia"],[data-testid=stMainBlockContainer] iframe {height:100dvh!important;border:0!important;display:block}
[data-testid=stMain]{overflow:hidden!important}
</style>""")
@st.cache_data(show_spinner=False)
def render(version):
    return build()
try:
    st.iframe(render(signature()),height=900,alt='EduBridge Indonesia')
except (ValueError,KeyError,OSError,IndexError) as exc:
    st.error(f'Data EduBridge belum lengkap. Periksa berkas proyek. {exc}')
