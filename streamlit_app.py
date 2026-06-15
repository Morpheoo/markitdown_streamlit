import os
import sys
import tempfile
from pathlib import Path

LOCAL_MARKITDOWN_SRC = Path(__file__).resolve().parent / "packages" / "markitdown" / "src"
if LOCAL_MARKITDOWN_SRC.exists():
    sys.path.insert(0, str(LOCAL_MARKITDOWN_SRC))

import streamlit as st
from markitdown import MarkItDown
try:
    from PIL import Image, ImageOps
except Exception:
    Image = None

ICON_PATH = str(Path(__file__).with_name("markdown_markdown_logo.ico"))

st.set_page_config(
    page_title="MarkItDown Web Converter",
    page_icon=ICON_PATH,
    layout="wide",
)


def _inject_custom_css():
    # Rosa mexicano: #E4007F ; Chinese red accent: #C4001D ; gold: #D4AF37
    css = f"""
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700&display=swap" rel="stylesheet">
    <style>
    html, body, [class^='css'] {{
        font-family: 'Noto Sans SC', 'Segoe UI', 'Microsoft Yahei', sans-serif;
        background: linear-gradient(180deg,#071019 0%, #0b0f14 60%);
        color: #f3f4f6;
    }}
    .stApp {{
        background-image: radial-gradient(rgba(196,0,29,0.03) 1px, transparent 1px);
        background-size: 40px 40px;
        padding: 24px 28px;
    }}
    .stButton>button, button {{
        background: linear-gradient(90deg, #E4007F 0%, #C4001D 100%);
        color: white;
        border: 1px solid rgba(212,175,55,0.15);
        box-shadow: 0 6px 18px rgba(196,0,29,0.18);
        padding: 10px 18px;
        border-radius: 12px;
        font-weight: 600;
    }}
    .stDownloadButton>button {{
        background: linear-gradient(90deg, #E4007F 0%, #C4001D 100%);
    }}
    .stHeader, header {{
        border-bottom: 2px solid rgba(212,175,55,0.08);
        padding-bottom: 8px;
        margin-bottom: 12px;
    }}
    .stMarkdown, .css-1d391kg pre, .stCodeBlock, code {{
        background: #091018;
        color: #f8f9fa;
        border-left: 4px solid #E4007F;
        padding: 12px;
        border-radius: 8px;
    }}
    .stAlert, .stInfo, .stSuccess {{
        border-left: 4px solid #C4001D;
    }}
    .title-icon {{
        width: 46px; height:46px; margin-right:12px; vertical-align:middle; border-radius:8px; box-shadow: 0 6px 20px rgba(196,0,29,0.25);
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


_inject_custom_css()

# Header: place icon above the title and color 'MarkItDown' in rosa mexicano
st.markdown("<div style='text-align:center'>", unsafe_allow_html=True)
if 'tinted' in globals() and tinted:
    try:
        st.image(tinted, width=80)
    except Exception:
        try:
            st.image(ICON_PATH, width=80)
        except Exception:
            pass
else:
    try:
        st.image(ICON_PATH, width=80)
    except Exception:
        pass

st.markdown(
    "<h1 style='margin:8px 0; font-size:42px; line-height:1'>"
    "<span style='color:#E4007F'>MarkItDown</span> "
    "<span style='color:#ffffff; font-weight:600; font-size:28px; vertical-align:middle'>Web Converter</span>"
    "</h1>",
    unsafe_allow_html=True,
)
st.markdown("</div>", unsafe_allow_html=True)

st.write("Sube cualquier documento compatible y convierte su contenido en Markdown descargable en un solo clic.")


def _tint_icon_to_png(src_path, tint_hex="#E4007F"):
    """Return a path to a temporary PNG image with the src icon tinted to tint_hex, or None on failure."""
    if Image is None:
        return None
    try:
        img = Image.open(src_path).convert("RGBA")
    except Exception:
        return None
    # Create a tint layer using the icon's alpha
    try:
        # Compute tint color
        r, g, b = tuple(int(tint_hex.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
        # Create tinted image matching size
        tint = Image.new("RGBA", img.size, (r, g, b, 0))
        # Use the icon's alpha (or luminance) as mask
        mask = ImageOps.grayscale(img)
        # Reduce mask intensity slightly to keep shape
        mask = mask.point(lambda p: int(p * 0.9))
        tint.putalpha(mask)
        # Composite on transparent background
        out = Image.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, 0)), tint)
        # Save to temporary file
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
        out.save(tmp.name, format="PNG")
        return tmp.name
    except Exception:
        return None


# Try to load and tint the provided icon; fallback to original ICON_PATH shown as image if tinting fails.
tinted = _tint_icon_to_png(ICON_PATH)
# Note: image shown above in header via Streamlit's image handling; avoid file:// HTML tags.

uploaded_file = st.file_uploader(
    "Selecciona un archivo para convertir",
    type=[
        "pdf",
        "docx",
        "pptx",
        "xlsx",
        "csv",
        "txt",
        "html",
        "ipynb",
        "md",
        "rtf",
        "zip",
        "msg",
        "mp3",
        "wav",
        "mp4",
    ],
    help="Puedes subir archivos locales compatibles con MarkItDown.",
)

if uploaded_file is not None:
    file_name = uploaded_file.name
    extension = Path(file_name).suffix.lower().lstrip(".")
    if extension == "":
        st.warning("El archivo no tiene extensión. Intenta cargar un archivo con extensión conocida.")
    else:
        with st.spinner(f"Convirtiendo {file_name} a Markdown..."):
            try:
                with tempfile.NamedTemporaryFile(delete=False, suffix=f".{extension}") as tmp:
                    tmp.write(uploaded_file.read())
                    tmp.flush()
                    tmp_path = tmp.name

                converter = MarkItDown()
                result = converter.convert_local(tmp_path)
                markdown_text = result.markdown

            except Exception as exc:
                st.error(f"Error al convertir el archivo: {exc}")
                markdown_text = None
            finally:
                if 'tmp_path' in locals() and os.path.exists(tmp_path):
                    try:
                        os.remove(tmp_path)
                    except OSError:
                        pass

        if markdown_text:
            st.success("Conversión completada ✅")
            output_name = f"{Path(file_name).stem}.md"

            cols = st.columns([2, 1])
            with cols[0]:
                st.subheader("Markdown generado")
                st.code(markdown_text, language="markdown")

            with cols[1]:
                st.subheader("Descargar")
                st.download_button(
                    label="Descargar archivo .md",
                    data=markdown_text,
                    file_name=output_name,
                    mime="text/markdown",
                )

            st.markdown("---")
            st.markdown(
                "Este convertidor usa el paquete `markitdown` del repositorio local. "
                "Si quieres, puedes ajustar los filtros o las opciones de conversión desde el código."
            )

else:
    st.info("Arrastra un archivo o haz clic en el área de carga para empezar.")
