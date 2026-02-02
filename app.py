import streamlit as st
from main import run_pipeline

def build_text_output(result):

    lines = []
    lines.append(f"TITLE: {result.title}\n")
    lines.append(f"TLDR:\n{result.summary.tldr}\n")

    lines.append("KEY POINTS:")
    for k in result.summary.key_points:
        lines.append(f"- {k}")

    lines.append("\nENTITIES:")
    lines.append(", ".join(result.summary.entities))

    lines.append("\nCLAIMS:")
    for c in result.summary.claims:
        lines.append(f"- {c}")

    lines.append("\nRISKS:")
    for r in result.summary.risks:
        lines.append(f"- {r}")

    return "\n".join(lines)

st.set_page_config(
    page_title="AI Web Research Agent",
    layout="centered"
)

st.title("🔎 AI Web Research Agent")
st.write("Paste a webpage URL to extract and summarize key information.")

url = st.text_input("Enter URL")

if st.button("Summarize"):

    if not url:
        st.warning("Please enter a URL")
    else:
        with st.spinner("Processing..."):
            try:
                result = run_pipeline(url)

                st.success("Summary generated")

                # ---------- DISPLAY ----------

                st.subheader("TL;DR")
                st.write(result.summary.tldr)

                st.subheader("Key Points")
                for kp in result.summary.key_points:
                    st.markdown(f"- {kp}")

                st.subheader("Entities")
                st.write(", ".join(result.summary.entities))

                st.subheader("Claims")
                for c in result.summary.claims:
                    st.markdown(f"- {c}")

                st.subheader("Risks")
                for r in result.summary.risks:
                    st.markdown(f"- {r}")

                # ---------- TEXT DOWNLOAD ----------

                text_output = build_text_output(result)

                st.download_button(
                    label="Download as TXT",
                    data=text_output,
                    file_name=f"{result.title}.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(str(e))



