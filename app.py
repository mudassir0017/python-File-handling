"""The File Cabinet: CRUD file handling with Python, pathlib and Streamlit."""
from html import escape
from pathlib import Path

import streamlit as st

# All files stay inside this folder, so the app can't touch anything else.
ROOT = Path("my_files")
ROOT.mkdir(exist_ok=True)

st.set_page_config(page_title="The File Cabinet", page_icon="🗂️", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;800&family=Courier+Prime&display=swap');
.stApp { background:#1F4E4A; }
.block-container { max-width:760px; padding-top:3rem; }
h1, h3, p, label, button { font-family:'Bricolage Grotesque',sans-serif !important; }
h1 { color:#F2D492 !important; font-size:3.4rem !important; line-height:1 !important; }
.sub { color:#DCEBE6; margin-bottom:1.5rem; }
.drawer { display:flex; flex-wrap:wrap; gap:14px; padding:22px 18px 16px;
  background:#163B38; border-bottom:10px solid #0F2B29; margin-bottom:2rem; }
.card { background:#FFFDF6; color:#1B2A41; padding:10px 14px; min-width:130px;
  border-top:6px solid #C8442F; font-family:'Courier Prime',monospace; }
.card small { display:block; opacity:.65; }
.empty { color:#DCEBE6; }
.stTabs [data-baseweb="tab-list"] { gap:4px; }
.stTabs [data-baseweb="tab"] { background:#D9B56B; padding:8px 22px;
  border-radius:12px 12px 0 0; }
.stTabs [data-baseweb="tab"] p { color:#1B2A41; font-weight:800; }
.stTabs [aria-selected="true"] { background:#F2D492; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display:none; }
.stTabs [data-baseweb="tab-panel"] { background:#F2D492; padding:24px;
  border-radius:0 12px 12px 12px; }
.stTabs [data-baseweb="tab-panel"] p, .stTabs label p { color:#1B2A41; }
textarea, input { font-family:'Courier Prime',monospace !important; }
.stButton button, .stFormSubmitButton button { background:#1B2A41; border:0; }
.stButton button p, .stFormSubmitButton button p { color:#FFFDF6 !important; }
.paper { background:#FFFDF6; color:#1B2A41; padding:12px 20px; white-space:pre-wrap;
  font-family:'Courier Prime',monospace; line-height:28px; min-height:140px;
  background-image:repeating-linear-gradient(transparent 0 27px,#B9CFE0 27px 28px);
  background-position:0 12px; }
</style>
""", unsafe_allow_html=True)


def safe_path(name):
    """Return a path inside ROOT, or None if the name is not a plain file name."""
    name = name.strip()
    if not name or name in {".", ".."} or "/" in name or "\\" in name:
        return None
    return ROOT / name


def done(message):
    """Refresh the cabinet and show a message after the refresh."""
    st.session_state.flash = message
    st.rerun()


if "flash" in st.session_state:
    st.toast(st.session_state.pop("flash"))

st.title("The File Cabinet")
st.markdown('<p class="sub">Create, read, update and delete files. Built with Python.</p>',
            unsafe_allow_html=True)

files = sorted(p.name for p in ROOT.iterdir() if p.is_file())
cards = "".join(
    f'<div class="card">{escape(f)}<small>{(ROOT / f).stat().st_size} bytes</small></div>'
    for f in files
) or '<span class="empty">The drawer is empty. Create your first file below.</span>'
st.markdown(f'<div class="drawer">{cards}</div>', unsafe_allow_html=True)

create, read, update, delete = st.tabs(["Create", "Read", "Update", "Delete"])

try:
    with create:
        with st.form("create_form"):
            name = st.text_input("File name", placeholder="notes.txt")
            data = st.text_area("Content")
            if st.form_submit_button("Create file"):
                path = safe_path(name)
                if path is None:
                    st.error("Enter a plain file name, such as notes.txt.")
                elif path.exists():
                    st.error("That file already exists. Choose another name.")
                else:
                    path.write_text(data, encoding="utf-8")
                    done(f"Created {path.name}")

    with read:
        if files:
            chosen = st.selectbox("Choose a file", files, key="read")
            text = (ROOT / chosen).read_text(encoding="utf-8")
            st.markdown(f'<div class="paper">{escape(text).replace(chr(10), "&#10;")}</div>',
                        unsafe_allow_html=True)
        else:
            st.write("Create a file first, then read it here.")

    with update:
        if files:
            chosen = st.selectbox("Choose a file", files, key="update")
            path = ROOT / chosen
            action = st.radio("Action", ["Rename", "Append", "Overwrite"], horizontal=True)
            label = "New file name" if action == "Rename" else "Content"
            with st.form("update_form", clear_on_submit=True):
                value = st.text_input(label) if action == "Rename" else st.text_area(label)
                if st.form_submit_button(f"{action} file"):
                    if action == "Rename":
                        new = safe_path(value)
                        if new is None:
                            st.error("Enter a plain file name, such as notes.txt.")
                        elif new.exists():
                            st.error("That name is taken. Choose another.")
                        else:
                            path.rename(new)
                            done(f"Renamed to {new.name}")
                    elif action == "Append":
                        with path.open("a", encoding="utf-8") as f:
                            f.write("\n" + value)
                        done(f"Appended to {chosen}")
                    else:
                        path.write_text(value, encoding="utf-8")
                        done(f"Overwrote {chosen}")
        else:
            st.write("Create a file first, then update it here.")

    with delete:
        if files:
            chosen = st.selectbox("Choose a file", files, key="delete")
            sure = st.checkbox(f"Yes, permanently delete {chosen}", key=f"sure_{chosen}")
            if st.button("Delete file", disabled=not sure):
                (ROOT / chosen).unlink()
                done(f"Deleted {chosen}")
        else:
            st.write("There is nothing to delete.")
except (OSError, UnicodeError) as err:
    st.error(f"The file operation failed: {err}")