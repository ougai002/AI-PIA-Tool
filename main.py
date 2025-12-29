import streamlit as st
from openai import OpenAI
from docx import Document
import io

# 1. 配置 AI 客户端
client = OpenAI(api_key="sk-0622e21e339e4612901f881a271990ac", base_url="https://api.deepseek.com")

# 2. 核心 AI 逻辑：Evaluator-Optimizer 模式
def run_pia_agent(project_description):
    # 第一步：Orchestrator 拆解业务流
    st.write("🔄 正在拆解业务流...")
    step1 = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": f"基于此业务描述，识别数据收集、存储、共享环节：{project_description}"}]
    ).choices[0].message.content

    # 第二步：Generator 生成风险点
    st.write("✍️ 正在比对个保法生成风险点...")
    step2 = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": f"基于此业务流，识别3个核心合规风险：{step1}"}]
    ).choices[0].message.content

    return step1, step2

# 3. Streamlit 界面设计
st.title("自动化 PIA 报告生成器")
desc = st.text_area("输入业务描述（如：HKTDC 注册表单业务逻辑）")

if st.button("生成报告"):
    flow, risks = run_pia_agent(desc)
    
    # 自动创建 Word 文档
    doc = Document()
    doc.add_heading('PIA Assessment Report', 0)
    doc.add_heading('Data Flow Analysis', level=1)
    doc.add_paragraph(flow)
    doc.add_heading('Risk Identification', level=1)
    doc.add_paragraph(risks)
    
    # 提供下载
    bio = io.BytesIO()
    doc.save(bio)
    st.download_button("📩 下载 Word 报告", data=bio.getvalue(), file_name="PIA_Report.docx")