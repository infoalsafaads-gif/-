import streamlit as st
import subprocess, tempfile, pathlib
import yt_dlp
st.set_page_config(page_title="AL SAFA Video", page_icon="🎬")
st.title("تحسين جودة الفيديو")
url=st.text_input("رابط الفيديو المصرح باستخدامه")
height=st.selectbox("الدقة", [1080,2160])
if st.button("تحسين الفيديو"):
    if not url.startswith(("https://","http://")):
        st.error("أدخل رابطاً صحيحاً")
        st.stop()
    try:
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)
            with st.spinner("تحميل ومعالجة الفيديو"):
                with yt_dlp.YoutubeDL({"outtmpl":str(p/"source.%(ext)s"),"format":"bv*+ba/b","merge_output_format":"mp4","noplaylist":True,"max_filesize":500*1024*1024}) as y:
                    y.download([url])
                src=next(p.glob("source.*"))
                out=p/"enhanced.mp4"
                subprocess.run(["ffmpeg","-y","-i",str(src),"-vf",f"deshake,hqdn3d=2:1.5:3:2.25,scale=-2:{height}:flags=lanczos,eq=contrast=1.03:saturation=1.05,unsharp=5:5:0.45","-c:v","libx264","-preset","fast","-crf","18","-c:a","aac","-b:a","192k","-movflags","+faststart",str(out)],check=True,timeout=7200,capture_output=True)
                st.session_state["video"]=out.read_bytes()
    except Exception as e:
        st.error(str(e))
if "video" in st.session_state:
    st.download_button("تحميل MP4",st.session_state["video"],"enhanced.mp4","video/mp4")
