"""Ghi content/index.json: mục lục toàn khoá và các mốc thi.

Module đã có file content/modules/<id>.json thì danh sách bài lấy từ file đó
(status "soan_xong"). Module chưa soạn dùng dàn bài dự kiến khai báo ở PLAN
(status "du_kien"); dàn bài dự kiến dựa trên mục lục của nguồn chính đã mở ngày 21/12/2026
và sẽ được chốt lại khi soạn module.

Dùng: python3 tools/build_index.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MILESTONES = [
    {"id": "thi-thu-1", "title": "Thi thử 1", "when": "cuối 06/2027", "sort": "2027-06-30", "tentative": False},
    {"id": "nasa-space-apps", "title": "NASA Space Apps", "when": "dự kiến 10–11/2027", "sort": "2027-10-15", "tentative": True},
    {"id": "thi-thu-2", "title": "Thi thử 2", "when": "cuối 02/2028", "sort": "2028-02-28", "tentative": False},
    {"id": "gdgoc", "title": "GDGoC Hackathon Vietnam", "when": "dự kiến 02–05/2028", "sort": "2028-03-15", "tentative": True},
]


def L(title, hours):
    return (title, hours)


PLAN = [
 {"id": "K1", "type": "core", "title": "Python nền tảng", "months": "01–03/2027", "hours": 110,
  "prerequisites": [], "final_project": "Chương trình dòng lệnh từ 200 dòng, đọc ghi CSV",
  "sources": ["MIT OCW 6.100L Fall 2022", "Kaggle Learn Python"], "outline_note": "", "lessons": []},
 {"id": "K2", "type": "core", "title": "Dòng lệnh, Git, GitHub", "months": "04/2027", "hours": 25,
  "prerequisites": ["K1"], "final_project": "Repo có README, 10 commit, 1 pull request",
  "sources": ["The Missing Semester", "Pro Git chương 1–3"],
  "outline_note": "Theo 5 bài đầu của The Missing Semester bản 2026 và mục lục Pro Git chương 1 đến 3.",
  "lessons": [
    L("Shell: Course Overview + Introduction to the Shell", 3), L("Command-line Environment", 3),
    L("Development Environment and Tools", 2.5), L("Debugging and Profiling", 2),
    L("Version Control and Git", 3), L("Pro Git chương 1: Getting Started", 2),
    L("Pro Git chương 2: Git Basics", 3.5), L("Pro Git chương 3: Git Branching", 3.5),
    L("Sản phẩm K2: repo có README, 10 commit, 1 pull request", 2.5)]},
 {"id": "K3", "type": "core", "title": "Dữ liệu và tư duy tính toán", "months": "05–06/2027", "hours": 60,
  "prerequisites": ["K2"], "final_project": "Notebook phân tích một bộ dữ liệu mở của NASA",
  "sources": ["MIT OCW 6.0002 Fall 2016, bài 1–10", "Kaggle Learn Pandas", "Kaggle Learn Data Visualization"],
  "outline_note": "Tên 10 lecture lấy từ trang Lecture Videos của 6.0002. Tên bài của Kaggle Learn Data Visualization chưa đọc được từ trang Kaggle, sẽ chốt khi soạn.",
  "lessons": [
    L("Lecture 1: Introduction and Optimization Problems", 4), L("Lecture 2: Optimization Problems", 4),
    L("Lecture 3: Graph-theoretic Models", 4), L("Lecture 4: Stochastic Thinking", 4),
    L("Lecture 5: Random Walks", 4), L("Lecture 6: Monte Carlo Simulation", 4),
    L("Lecture 7: Confidence Intervals", 4), L("Lecture 8: Sampling and Standard Error", 4),
    L("Lecture 9: Understanding Experimental Data", 4), L("Lecture 10: Understanding Experimental Data (cont.)", 4),
    L("Kaggle Learn Pandas, phần 1: tạo, đọc, ghi, chọn và tóm tắt dữ liệu", 3.5),
    L("Kaggle Learn Pandas, phần 2: gom nhóm, kiểu dữ liệu, giá trị thiếu, ghép bảng", 3.5),
    L("Kaggle Learn Data Visualization, phần 1", 3), L("Kaggle Learn Data Visualization, phần 2", 3),
    L("Sản phẩm K3: notebook phân tích một bộ dữ liệu mở của NASA", 5)]},
 {"id": "K4", "type": "core", "title": "Dựng ứng dụng và triển khai", "months": "07–08/2027", "hours": 70,
  "prerequisites": ["K3"], "final_project": "Web app có link công khai",
  "sources": ["MIT 6.102 Software Construction Spring 2025 (Reading 2, 4, 13)", "MIT Missing Semester: Debugging and Profiling", "MDN HTTP", "FastAPI Tutorial", "Streamlit docs"],
  "outline_note": "Xét nguồn MIT trước: 6.102 có bài đọc công khai về đặc tả, kiểm thử, gỡ lỗi (CC BY-SA) dùng làm bài 1, 17, 18; 6.1040 Software Design có lịch công khai nhưng các PDF bài giảng không mở được ngày 31/12/2026 nên không dùng; MIT không có khoá công khai về FastAPI hay Streamlit nên phần đó dùng tài liệu chính thức. Các trang FastAPI Tutorial - User Guide theo thứ tự mục lục; Streamlit theo Get started và Deploy.",
  "lessons": [
    L("FastAPI: First Steps", 3), L("Path Parameters và Query Parameters", 3.5), L("Request Body", 3.5),
    L("Validation cho query parameter và path parameter", 4),
    L("Body: Multiple Parameters, Fields, Nested Models", 3.5),
    L("Example data, Extra Data Types, Cookie và Header Parameters", 3),
    L("Response Model, Extra Models, Response Status Code", 4), L("Form Data và Request Files", 3),
    L("Handling Errors, Path Operation Configuration, JSON Compatible Encoder, Body - Updates", 3.5),
    L("Dependencies", 4.5), L("Security: OAuth2 với Password, Bearer và JWT", 4.5),
    L("Middleware và CORS", 2.5), L("SQL (Relational) Databases", 4.5),
    L("Bigger Applications - Multiple Files", 3.5),
    L("Background Tasks, Metadata and Docs URLs, Static Files", 3), L("Testing và Debugging", 3.5),
    L("Streamlit: Installation và Fundamentals", 3.5), L("Streamlit: First steps", 4),
    L("Streamlit: triển khai lên Streamlit Community Cloud", 3),
    L("Sản phẩm K4: web app có link công khai", 5)]},
 {"id": "K5", "type": "core", "title": "Học máy cơ bản", "months": "09–10/2027", "hours": 110,
  "prerequisites": ["K4"], "final_project": "Mô hình có tập validation, gắn vào app K4",
  "sources": ["MIT OCW 18.05 Spring 2022, Class 1–6", "MIT 6.036 trên Open Learning Library, tuần 1–7 (video YouTube nhúng)", "MIT 6.390 course notes", "Google ML Crash Course"],
  "outline_note": "Xét nguồn MIT trước: hai bài đầu là 18.05 (xác suất), 14 bài tiếp là 6.036 tuần 1–7 với video bài giảng trên Open Learning Library và course notes 6.390; 10 bài sau là ML Crash Course của Google để ôn theo cách trình bày thực hành; hai module AutoML và Intro to Large Language Models không nằm trong K5 (LLM học ở R4 và K7). Exercises, Lab, Homework của 6.036 cần tài khoản Open Learning Library miễn phí; trang Classes của 18.05 không mở được bằng công cụ đọc web ngày 31/12/2026 nên bài đọc Class 4–6 chưa xác minh link riêng.",
  "lessons": [
    L("ML Crash Course: Linear Regression", 4), L("ML Crash Course: Logistic Regression", 3.5),
    L("ML Crash Course: Classification", 4), L("ML Crash Course: Working with Numerical Data", 4),
    L("ML Crash Course: Working with Categorical Data", 3.5),
    L("ML Crash Course: Datasets, Generalization, and Overfitting", 4),
    L("ML Crash Course: Neural Networks", 4.5), L("ML Crash Course: Embeddings", 3.5),
    L("ML Crash Course: Production ML Systems", 3), L("ML Crash Course: ML Fairness", 2.5),
    L("18.05 Unit 1, Class 1–3: đếm, xác suất có điều kiện, Bayes", 3),
    L("18.05 Unit 1, Class 4–6: biến ngẫu nhiên, kỳ vọng, phương sai", 3),
    L("6.036 Week 1: Basics (bài đọc và exercises)", 4.5), L("6.036 Week 1: Homework 1", 4.5),
    L("6.036 Week 2: Perceptrons (bài đọc và exercises)", 4.5), L("6.036 Week 2: lab và homework", 4.5),
    L("6.036 Week 3: Features (bài đọc và exercises)", 4.5), L("6.036 Week 3: lab và homework", 4.5),
    L("6.036 Week 4: Margin Maximization (bài đọc và exercises)", 4.5), L("6.036 Week 4: lab và homework", 4.5),
    L("6.036 Week 5: Regression (bài đọc và exercises)", 4.5), L("6.036 Week 5: lab và homework", 4.5),
    L("6.036 Week 6: Neural Networks I (bài đọc và exercises)", 4.5), L("6.036 Week 6: lab và homework", 4.5),
    L("6.036 Week 7: Neural Networks II (bài đọc và exercises)", 4.5), L("6.036 Week 7: homework", 4),
    L("Sản phẩm K5: mô hình có tập validation, gắn vào app K4", 5)]},
 {"id": "K6", "type": "core", "title": "Học sâu cơ bản", "months": "11–12/2027", "hours": 60,
  "prerequisites": ["K5"], "final_project": "Tinh chỉnh một mô hình nhỏ trên RTX 5070",
  "sources": ["MIT 6.S191 bản 2026 (video và slide công khai, lab trên GitHub)", "MIT 6.036 trên Open Learning Library, tuần 8–11 (video YouTube nhúng)", "MIT 6.390 course notes"],
  "outline_note": "Toàn bộ nguồn là MIT. Trang 6.S191 2027 (04–08/01/2027) còn ghi slide và video coming soon nên dùng bản 2026 tại introtodeeplearning.com/2026 với 6 bài giảng có video; 3 Software Lab lấy từ repo GitHub MITDeepLearning/introtodeeplearning (giấy phép MIT, chạy trên Colab). Thứ tự bài xếp theo kiến thức: mạng tích chập của 6.036 trước bài thị giác của 6.S191, RNN của 6.036 trước bài chuỗi và attention. Lời giải chạy bằng PyTorch trên CPU trong workspace; bài sản phẩm cần GPU của người học.",
  "lessons": [
    L("6.S191 Lecture 1: Intro to Deep Learning", 4), L("6.S191 Lecture 2: Deep Sequence Modeling", 4),
    L("6.S191 Software Lab 1: Deep Learning in Python; Music Generation", 5),
    L("6.S191 Lecture 3: Deep Computer Vision", 4), L("6.S191 Lecture 4: Deep Generative Modeling", 4),
    L("6.S191 Software Lab 2: Facial Detection Systems", 5),
    L("6.S191 Lecture 5: Deep Reinforcement Learning", 3.5), L("6.S191 Lecture 6: New Frontiers", 3),
    L("6.S191 Software Lab 3: Fine-Tune an LLM, You Must!", 5),
    L("6.036 Week 8: Convolutional Neural Networks", 4.5),
    L("6.036 Week 9: State Machines and Markov Decision Processes", 3.5),
    L("6.036 Week 10: Reinforcement Learning", 3.5), L("6.036 Week 11: Recurrent Neural Networks", 4.5),
    L("Sản phẩm K6: tinh chỉnh một mô hình nhỏ trên RTX 5070", 5)]},
 {"id": "K7", "type": "core", "title": "Ứng dụng LLM và AI agent", "months": "01–02/2028", "hours": 70,
  "prerequisites": ["K6"], "final_project": "Agent gọi ít nhất 2 công cụ, có 20 câu kiểm thử",
  "sources": ["MIT 6.390 course notes, chương Transformers (mở đầu)", "Hugging Face LLM Course chương 1–4", "Hugging Face Agents Course Unit 1–4", "Gemini API quickstart và Pricing"],
  "outline_note": "Xét MIT trước: MIT không có khoá công khai miễn phí về LLM ứng dụng và agent, nên chỉ lấy chương Transformers của 6.390 notes làm bài mở đầu; phần còn lại dùng Hugging Face LLM Course (chương 1–4, mở không cần tài khoản) và Agents Course (Unit 1–4; quiz, notebook Colab và nộp Space cần tài khoản miễn phí), cuối cùng là Gemini API quickstart (cần khoá API; hạng Free dùng dữ liệu để cải thiện sản phẩm theo trang Pricing). Mọi trang nguồn đã mở ngày 31/12/2026. Lời giải chạy trên CPU với mô hình khởi tạo ngẫu nhiên hoặc máy chủ giả lập vì workspace không tải được mô hình từ Hub.",
  "lessons": [
    L("LLM Course chương 1: Transformer models, phần 1", 3.5), L("LLM Course chương 1: Transformer models, phần 2", 3.5),
    L("LLM Course chương 2: Using 🤗 Transformers, phần 1", 4), L("LLM Course chương 2: Using 🤗 Transformers, phần 2", 4),
    L("LLM Course chương 3: Fine-tuning a pretrained model, phần 1", 4.5),
    L("LLM Course chương 3: Fine-tuning a pretrained model, phần 2", 4.5),
    L("LLM Course chương 4: Sharing models and tokenizers", 3.5),
    L("Agents Course Unit 1: Introduction to Agents, phần 1", 4), L("Agents Course Unit 1: Introduction to Agents, phần 2", 4),
    L("Agents Course Unit 2.1: The smolagents framework", 4.5), L("Agents Course Unit 2.2: The LlamaIndex framework", 4),
    L("Agents Course Unit 2.3: The LangGraph framework", 4.5), L("Agents Course Unit 3: Use Case for Agentic RAG", 4.5),
    L("Agents Course Unit 4: Final Project - Create, Test, and Certify Your Agent", 5),
    L("Gemini API quickstart", 3), L("Sản phẩm K7: agent gọi ít nhất 2 công cụ, có 20 câu kiểm thử", 5)]},
 {"id": "K8", "type": "core", "title": "Demo, thuyết trình, an toàn cho ứng dụng AI", "months": "03/2028", "hours": 40,
  "prerequisites": ["K7"], "final_project": "Video demo 3 phút, 10 ca thử prompt injection",
  "sources": ["MIT OCW RES.16-9960 The Engineering Student's Guide to Effective Technical Communication (Spring 2026): Effective Presentations, Figure Design, Websites and Portfolios (video YouTube nhúng, phiếu hoạt động PDF và DOCX)", "OWASP Top 10 for LLM Applications 2025 (10 trang rủi ro, CC BY-SA)", "PortSwigger Web Security Academy: Web LLM attacks (lý thuyết mở; 3 lab cần tài khoản miễn phí)"],
  "outline_note": "Xét MIT trước: phần demo và thuyết trình lấy 3 trong 13 trang của RES.16-9960 (địa chỉ đúng của khoá là res-16-9960-the-engineering-students-guide-to-effective-technical-communication-spring-2026; mã video đọc từ trang và kiểm bằng YouTube oEmbed). MIT không có khoá công khai về an toàn ứng dụng LLM nên phần an toàn dùng OWASP (bản 2025, gộp 10 rủi ro thành 5 bài) và PortSwigger (lý thuyết và 3 lab Web LLM attacks). Mọi trang đã mở ngày 31/12/2026. Lời giải là mô phỏng cục bộ (FastAPI TestClient, LLM giả theo luật, sklearn) để học cơ chế tấn công và phòng thủ trên hệ thống của chính người học.",
  "lessons": [
    L("RES.16-9960: Effective Presentations", 4), L("RES.16-9960: Figure Design", 3),
    L("RES.16-9960: Websites and Portfolios", 3), L("OWASP LLM01:2025 Prompt Injection", 4),
    L("OWASP LLM02 Sensitive Information Disclosure và LLM07 System Prompt Leakage", 3),
    L("OWASP LLM05 Improper Output Handling và LLM06 Excessive Agency", 3.5),
    L("OWASP LLM03 Supply Chain, LLM04 Data and Model Poisoning, LLM08 Vector and Embedding Weaknesses", 3),
    L("OWASP LLM09 Misinformation và LLM10 Unbounded Consumption", 2.5),
    L("PortSwigger Web LLM attacks: lý thuyết", 4), L("PortSwigger Web LLM attacks: labs", 4),
    L("Sản phẩm K8: video demo 3 phút, 10 ca thử prompt injection", 5)]},
 {"id": "R1", "type": "branch", "title": "Dữ liệu Trái đất và khí hậu", "months": "sau K3", "hours": 15,
  "prerequisites": ["K3"], "final_project": "Phân tích ngắn một bộ dữ liệu Trái đất",
  "for_contests": ["NASA Space Apps"],
  "sources": ["MIT Climate Portal: MIT Climate Primer (4 phần, 11 chương) và Explainers", "NASA: video ARSET Introduction to Satellite Remote Sensing (kênh NASA Video), bài Remote Sensing của Earth Observatory (science.nasa.gov), định nghĩa mức xử lý của NSIDC DAAC, Earthdata Search, Earthdata Cloud Cookbook (NASA Openscapes)", "earthaccess (thư viện mở của cộng đồng NASA, giấy phép MIT) và xarray"],
  "outline_note": "Xét MIT trước: nền khoa học khí hậu lấy từ MIT Climate Primer (climateprimer.mit.edu, bản cập nhật 2024) và hai Explainer của MIT Climate Portal; phần dữ liệu lúc soạn dùng NASA Earthdata; ngày 01/01/2027 kiểm trên máy người dùng thấy earthdata.nasa.gov trả 403 (CloudFront) từ Việt Nam nên đổi sang video ARSET trên YouTube, Earth Observatory trên science.nasa.gov, NSIDC và Earthdata Cloud Cookbook; Earthdata Search (search.earthdata.nasa.gov) vẫn mở được. Tải dữ liệu thật cần tài khoản Earthdata Login miễn phí; lời giải dùng tệp NetCDF tự sinh để luyện xarray và pipeline chạy offline. Mọi trang đã mở ngày 31/12/2026.",
  "lessons": [
    L("NASA ARSET: viễn thám cơ bản và tìm dữ liệu bằng Earthdata Search", 3), L("NASA Earthdata: tải và đọc một bộ dữ liệu", 3.5),
    L("MIT Climate Portal: Climate Primer", 3), L("MIT Climate Portal: Explainers chọn lọc", 2.5),
    L("Sản phẩm R1: phân tích ngắn một bộ dữ liệu Trái đất", 3)]},
 {"id": "R2", "type": "branch", "title": "Ý tưởng, mô hình kinh doanh, hồ sơ đề xuất", "months": "sau K2", "hours": 25,
  "prerequisites": ["K2"], "final_project": "Hồ sơ đề xuất cho một ý tưởng dự thi",
  "for_contests": ["Cuộc thi yêu cầu hồ sơ đề xuất hoặc mô hình kinh doanh"],
  "sources": ["MIT OCW 15.390 New Enterprises (Spring 2013), Bill Aulet: 12 Video Tutorials (9 video YouTube nhúng, 3 video lưu trên archive.org), Lecture Notes, Assignments"],
  "outline_note": "Toàn bộ nguồn là MIT. 12 video tutorial gom theo chủ đề thành 5 bài, Lecture Notes và Assignments làm 2 bài còn lại; mã YouTube đọc từ từng trang video (Lecture 8, 9, 10 không có mã vì video lưu trên archive.org). Mọi trang đã mở ngày 31/12/2026. Lời giải là các công cụ tính (sanity check, ma trận phân khúc, TAM, kinh tế đơn vị, mô hình tài chính 36 tháng, kiểm hồ sơ) với số liệu minh hoạ.",
  "lessons": [
    L("15.390 Lecture 1–2: What is Entrepreneurship; What is Innovation", 3),
    L("15.390 Lecture 3–5: Varieties of Innovation; Three Ways to Start a Company; Six Myths of Entrepreneurship", 3),
    L("15.390 Lecture 6–7: How to Do Market Segmentation; What is a Beachhead Market", 4),
    L("15.390 Lecture 8–10: Our Passion for Entrepreneurship at MIT; Market Segmentation with SensAble Technologies", 3.5),
    L("15.390 Lecture 11–12: From Passion to Idea or Technology; What Makes a Business", 3.5),
    L("15.390 Lecture Notes và Assignments: kinh tế đơn vị của một ý tưởng", 3.5),
    L("Sản phẩm R2: hồ sơ đề xuất cho một ý tưởng dự thi", 4.5)]},
 {"id": "R3", "type": "branch", "title": "Fintech và trải nghiệm khách hàng ngân hàng", "months": "sau K5", "hours": 20,
  "prerequisites": ["K5"], "final_project": "Bản phân tích một hành trình khách hàng ngân hàng",
  "for_contests": ["Hackathon về fintech, ngân hàng"],
  "sources": ["MIT OCW 15.S08 FinTech: Shaping the Financial World (Spring 2020), Gary Gensler: 7 class có video YouTube nhúng, slide PDF, bài đọc, câu hỏi chuẩn bị; Assignments; Instructor Insights"],
  "outline_note": "Toàn bộ nguồn là MIT. Chọn 7 trong 12 class gắn với AI và trải nghiệm khách (Class 1, 2, 3, 4, 6, 7, 8; bỏ blockchain, trading, insurance, coronavirus, conclusion); mã YouTube đọc từ từng trang class. Khoá dạy Spring 2020 nên ví dụ công ty là của 2019 đến 2020, bài học là khung phân tích. Lời giải là nguyên mẫu chạy offline: phễu, chatbot ý định, công bằng tín dụng, API đồng ý, máy trạng thái thanh toán, thẻ điểm, kinh tế neobank. Mọi trang đã mở ngày 31/12/2026.",
  "lessons": [
    L("15.S08 Class 1: Intro & Key Technological Trends", 2.5), L("15.S08 Class 2: AI & Machine Learning", 2.5),
    L("15.S08 Class 3: AI in Finance", 3), L("15.S08 Class 4: Open API & Marketing Channels", 2.5),
    L("15.S08 Class 6: Payments", 2.5), L("15.S08 Class 7: Credit & Lending", 2.5),
    L("15.S08 Class 8: Challenger Banks", 2),
    L("Sản phẩm R3: bản phân tích một hành trình khách hàng ngân hàng", 2.5)]},
 {"id": "R4", "type": "branch", "title": "Công cụ AI và viết prompt", "months": "sau K1", "hours": 10,
  "prerequisites": ["K1"], "final_project": "Bộ prompt có ca thử cho một tác vụ học tập",
  "for_contests": ["Mọi cuộc thi có dùng công cụ AI"],
  "sources": ["Google ML Crash Course, module Intro to Large Language Models (4 trang, 45 phút)", "Gemini API: quickstart, Prompt design strategies, Pricing", "MIT 6.390 notes Chapter 9 (đọc mở rộng)"],
  "outline_note": "Xét MIT trước: MIT không có khoá công khai về viết prompt; nền transformer đã lấy từ MIT 6.390 ở K7 bài 1 và dẫn lại ở đọc mở rộng. Dùng Google ML Crash Course (mở, không cần tài khoản) và tài liệu Gemini API (khoá API miễn phí; trang Pricing ghi hạng Free dùng nội dung để cải thiện sản phẩm, có hạn mức). Lời giải dùng LLM giả lập nên chạy không cần khoá. Mọi trang đã mở ngày 31/12/2026.",
  "lessons": [
    L("ML Crash Course: Intro to Large Language Models", 3.5), L("Gemini API quickstart", 3),
    L("Sản phẩm R4: bộ prompt có ca thử cho một tác vụ học tập", 3.5)]},
 {"id": "R5", "type": "branch", "title": "An ninh mạng, tấn công và phòng thủ hệ thống AI", "months": "sau K8", "hours": 40,
  "prerequisites": ["K8"], "final_project": "Báo cáo tấn công và phòng thủ một ứng dụng LLM tự dựng",
  "for_contests": ["CTF và cuộc thi an ninh mạng"],
  "sources": ["MIT OCW 6.858 Computer Systems Security (Fall 2014): Lecture 1, 2, 8, 9, 12 (video YouTube nhúng)", "CTF Primer và Challenge Library của CyLab Security Academy, tên mới của picoCTF từ 08/05/2026 (Primer đọc mở; Library cần tài khoản)", "PortSwigger Web Security Academy: Web LLM attacks, AI-powered scanner vulnerabilities (lab cần tài khoản)"],
  "outline_note": "Xét MIT trước: 5 bài giảng 6.858 làm khung tư duy (mô hình đe doạ, chiếm luồng điều khiển, an ninh web, an ninh mạng). picoPrimer đọc được toàn bộ nên đặt tên chương cho 5 bài; Ngày 01/01/2027 các địa chỉ picoctf.org không còn mở được, đã đổi sang primer.cylabacademy.org và learn.cylabacademy.org/library (cần tài khoản). Lời giải trong module là mã phòng thủ, phân tích và kiểm tra (kiểm tệp, mật mã dùng đúng, bộ kiểm hộp đen, sanitizer trên mã của mình, đặc quyền agent, lớp mạng), không chứa mã khai thác; thực hành tấn công chỉ trên picoGym và lab PortSwigger. Mọi trang đã mở ngày 31/12/2026.",
  "lessons": [
    L("picoCTF: Get Started và picoPrimer, phần 1", 4), L("picoPrimer, phần 2", 4), L("picoPrimer, phần 3", 4),
    L("picoPrimer, phần 4", 4), L("picoGym, nhóm bài thứ nhất", 4), L("picoGym, nhóm bài thứ hai", 4),
    L("picoGym, nhóm bài thứ ba", 4), L("PortSwigger Web LLM attacks: các lab còn lại", 3.5),
    L("PortSwigger: AI-powered scanner vulnerabilities", 3.5),
    L("Sản phẩm R5: báo cáo tấn công và phòng thủ một ứng dụng LLM tự dựng", 5)]},
 {"id": "R6", "type": "branch", "title": "Đóng gói bằng container", "months": "sau K4", "hours": 12,
  "prerequisites": ["K4"], "final_project": "App K4 chạy trong container",
  "for_contests": ["Cuộc thi yêu cầu nộp ứng dụng đóng gói"],
  "sources": ["MIT Missing Semester 2026: Packaging and Shipping Code (video YouTube nhúng)", "Docker Docs: Get started with Docker containers (4 bước)", "FastAPI in Containers - Docker"],
  "outline_note": "Xét MIT trước: bài Packaging and Shipping Code của The Missing Semester 2026 làm bài mở đầu; ba bài sau theo learning path chính thức của Docker (bước What is a container? gộp vào bài 1 và 2); bài sản phẩm theo trang Docker của FastAPI. Mọi trang đã mở ngày 31/12/2026. Lời giải .sh chạy bằng Docker thật (python:3.12-slim, redis:7-alpine).",
  "lessons": [
    L("MIT Missing Semester: Packaging and Shipping Code", 2.5), L("Docker: chạy container đầu tiên", 2.5),
    L("Docker: giữ dữ liệu bằng volume và bind mount", 2.5), L("Docker: nhiều container với Compose", 2.5),
    L("Sản phẩm R6: app K4 chạy trong container", 2.5)]},
 {"id": "R7", "type": "branch", "title": "Tối ưu độ chính xác và tốc độ suy luận", "months": "sau K6", "hours": 20,
  "prerequisites": ["K6"], "final_project": "Báo cáo đo độ chính xác và tốc độ suy luận trước và sau tối ưu",
  "for_contests": ["Cuộc thi chấm theo độ chính xác hoặc tốc độ mô hình"],
  "sources": ["MIT 6.5940 TinyML and Efficient Deep Learning Computing, Fall 2024 (video YouTube nhúng, slide)", "MIT 6.036 Week 7 trên Open Learning Library", "Kaggle Learn Intermediate Machine Learning (7 bài)", "ONNX Runtime: Quantize ONNX models"],
  "outline_note": "Xét MIT trước: phần tốc độ suy luận lấy từ MIT 6.5940 (Lecture 3, 5, 9, 13), sát chủ đề hơn 6.S191 Lecture 6 trong dàn bài cũ nên bài đó chuyển thành đọc mở rộng; giữ 6.036 Week 7 và Kaggle Intermediate Machine Learning theo BRIEF. Tên bảy bài của Kaggle đọc bằng trình duyệt; trang ghi khoá là Legacy. Mọi trang đã mở ngày 31/12/2026. Lời giải chạy trên CPU với bộ chữ số có sẵn trong scikit-learn.",
  "lessons": [
    L("Kaggle Intermediate ML, phần 1: giá trị thiếu, biến phân loại, pipeline", 2.5),
    L("Kaggle Intermediate ML, phần 2: cross-validation, XGBoost, rò rỉ dữ liệu", 2.5),
    L("MIT 6.036 Week 7: tối ưu huấn luyện để tăng độ chính xác", 2.5),
    L("MIT 6.5940 Lecture 3: Pruning, cắt tỉa mạng", 3), L("MIT 6.5940 Lecture 5: Quantization, lượng tử hoá", 3),
    L("MIT 6.5940 Lecture 9 và 13: Knowledge Distillation, triển khai LLM", 3),
    L("Sản phẩm R7: báo cáo đo độ chính xác và tốc độ suy luận", 4)]},
]


def contests_by_module():
    """Tên các cuộc thi cần tới từng module, lấy từ content/contests.json."""
    path = ROOT / "content" / "contests.json"
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    out = {}
    for c in data["contests"]:
        for mid in list(c["core"] or []) + list(c["branches"]):
            out.setdefault(mid, []).append(c["title"])
    return out


def main():
    by_module = contests_by_module()
    modules = []
    for order, plan in enumerate(PLAN, 1):
        mid = plan["id"]
        entry = {k: plan[k] for k in ("id", "type", "title", "months", "hours", "prerequisites", "final_project", "sources")}
        entry["order"] = order
        entry["for_contests"] = by_module.get(mid) or plan.get("for_contests", [])
        path = ROOT / "content" / "modules" / f"{mid}.json"
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            if data.get("for_contests") != entry["for_contests"]:   # giữ file module khớp với contests.json
                data["for_contests"] = entry["for_contests"]
                path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            entry["status"] = "soan_xong"
            entry["outline_note"] = ""
            entry["lessons"] = [{"id": x["id"], "title": x["title"], "hours": x["hours"], "order": x["order"]} for x in data["lessons"]]
        else:
            entry["status"] = "du_kien"
            entry["outline_note"] = plan["outline_note"]
            entry["lessons"] = [{"id": f"{mid}-B{i:02d}", "title": t, "hours": h, "order": i}
                                for i, (t, h) in enumerate(plan["lessons"], 1)]
        total = sum(x["hours"] for x in entry["lessons"])
        assert abs(total - plan["hours"]) <= 0.1 * plan["hours"] + 1e-9, (mid, total, plan["hours"])
        entry["lesson_hours"] = total
        modules.append(entry)
    # Module có file JSON nhưng không nằm trong PLAN: tự thêm vào mục lục từ chính file đó.
    known = {m["id"] for m in modules}
    for path in sorted((ROOT / "content" / "modules").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["id"] in known:
            continue
        lessons = [{"id": x["id"], "title": x["title"], "hours": x["hours"], "order": x["order"]} for x in data["lessons"]]
        providers = []
        for x in data["lessons"]:
            name = x["primary_source"]["provider"]
            if name and name not in providers:
                providers.append(name)
        modules.append({
            "id": data["id"], "type": data["type"], "title": data["title"], "months": data["months"],
            "hours": data["hours"], "prerequisites": data["prerequisites"], "final_project": data["final_project"],
            "sources": providers, "order": len(modules) + 1, "for_contests": data["for_contests"],
            "status": "soan_xong", "outline_note": "", "lessons": lessons,
            "lesson_hours": sum(x["hours"] for x in lessons)})
    index = {"updated": "2026-12-21", "milestones": MILESTONES, "modules": modules}
    out = ROOT / "content" / "index.json"
    out.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for m in modules:
        print(f"{m['id']:>3} {m['status']:<9} {len(m['lessons']):>2} bài {m['lesson_hours']:>6} / {m['hours']} giờ")
    print("tổng:", sum(len(m["lessons"]) for m in modules), "bài,", sum(m["lesson_hours"] for m in modules), "giờ")


if __name__ == "__main__":
    main()
