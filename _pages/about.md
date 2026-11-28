---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>

I am **Qihui Zhang (张祺珲)**, a Master's student at the <a href='https://www.ece.pku.edu.cn/'>School of Electronic and Computer Engineering</a>, <a href='https://english.pku.edu.cn/'><img src="images/pku.png" style='width: 1.2em; vertical-align: sub;'> Peking University</a>, advised by <a href='https://yuanli2333.github.io/'>Prof. Li Yuan</a>. Prior to PKU, I received my B.Eng. degree in Software Engineering from **Sichuan University** (Top 2%, GPA 3.91/4.00), with visiting research experience at **LAIR, Lehigh University** (advised by Prof. Lichao Sun) and **NUS**. Currently, I am a Research Intern in Multimodal Post-Training at <a href='https://seed.bytedance.com/'><img src="images/seed_logo.png" style='height: 0.95em; vertical-align: baseline;'></a>, working on the *Seedream* and *Seedance* series. Previously, I interned at Alibaba <a href='https://damo.alibaba.com/'><img src="images/DAMO.png" style='height: 1.2em; vertical-align: sub;'> DAMO Academy</a> (mentored by <a href='https://ybsong00.github.io'>Dr. Yibing Song</a>) and the **PKU & Rabbitpre AI Joint Lab**.

My research centers on building **capable, aligned, and trustworthy multimodal foundation models**, focusing on **(1) Multimodal Post-Training & RL** (reward modeling, verifiers, and RLHF/RLVR for visual generation and editing), **(2) Automated Evaluation & Human Alignment** (*MLLM-as-a-Judge* and zero-shot/unsupervised reward signals), and **(3) Model Safety & Trustworthiness**. I have published **15+ papers** at premier venues including **CVPR, NeurIPS, ICML, ICLR, AAAI, and NAACL** (with multiple **Oral** and **Spotlight** presentations), accumulating **<span id="total_cit_approx">3,500+</span> citations** (<a href='https://scholar.google.com/citations?user=ZdgtY0EAAAAJ'><img src="https://img.shields.io/endpoint?logo=Google%20Scholar&url=https%3A%2F%2Fraw.githubusercontent.com%2FMask-Hui%2FMask-Hui.github.io%2Fgoogle-scholar-stats%2Fgs_data_shieldsio.json&labelColor=f6f6f6&color=9cf&style=flat&label=citations" style="vertical-align: middle;"></a>) on [Google Scholar](https://scholar.google.com/citations?user=ZdgtY0EAAAAJ). I am also a two-time recipient of the **National Scholarship** (Top 0.2%). Feel free to reach out via email at `qhzhang25@stu.pku.edu.cn` for academic discussions and collaborations.


<span class='anchor' id='news'></span>
# 🔥 News
- *2026.09.25:* &nbsp;🎉🎉 **Read It Back (SpectraReward)** has been accepted by **NeurIPS** 2026 <strong>(Spotlight)</strong>!
- *2026.05.01:* &nbsp;🎉🎉 **Clipping Bottleneck** has been accepted by **ICML** 2026!
- *2025.10.21:* &nbsp;🎉🎉 **TrustGen** has been accepted by **ICLR** 2026!
- *2025.10.21:* &nbsp;🎉🎉 **AsFT** **(Oral)** and **REACT-LLM** have been accepted by **AAAI** 2026!
- *2025.10.21:* &nbsp;🎉🎉 We have released the technical report, code, and weights of **UniWorld-V2 (Edit-R1)**!
- *2025.09.15:* &nbsp;🎉🎉 **CoT-lized Diffusion** has been accepted by **NeurIPS** 2025!
- *2025.02.27:* &nbsp;🎉🎉 **UPME** has been accepted by **CVPR** 2025!
- *2025.01.23:* &nbsp;🎉🎉 Three papers (**Justice or Prejudice?**, **DataGen**, **GUI-World**) have been accepted by **ICLR** 2025!

<details>
<summary>Old News</summary>
<ul>
  <li>2024.09.29: &nbsp;🎉🎉 I will continue my research career and study at <strong>Peking University</strong>!</li>
  <li>2024.09.25: &nbsp;🎉🎉 HonestLLM has been accepted by <strong>NeurIPS</strong> 2024! Congratulations to <a href="https://flossiee.github.io/">Chujie</a>!</li>
  <li>2024.08.25: &nbsp;🎉🎉 I have started my internship in <strong>Alibaba DAMO Academy</strong>!</li>
  <li>2024.07.04: &nbsp;🎉🎉 Cliff has been accepted by <strong>ECAI</strong> 2024! Congratulations to <a href="https://scholar.google.com/citations?user=kFWimw4AAAAJ">Xiao</a>!</li>
  <li>2024.05.02: &nbsp;🎉🎉 TrustLLM has been accepted by <strong>ICML</strong> 2024! Congratulations to <a href="https://howiehwong.github.io/">Yue</a>!</li>
  <li>2024.05.02: &nbsp;🎉🎉 MLLM-as-a-Judge has been accepted by <strong>ICML</strong> 2024 <strong>(Oral)</strong>! Congratulations to <a href="https://dongping-chen.github.io/">Dongping</a>! </li>
  <li>2024.03.14: &nbsp;🎉🎉 MixSet (LLM-as-a-Coauthor) has been accepted by <strong>NAACL</strong> 2024 Findings! Congratulations to <a href="https://flossiee.github.io/">Chujie</a>, <a href="https://dongping-chen.github.io/">Dongping</a>! </li>
</ul>
</details>


<span class='anchor' id='publications'></span>
# 📝 Publications 

| NeurIPS 2026 (Spotlight) | CVPR 2025 | ICML 2026 | ICLR 2026 | AAAI 2026 × 2 | NeurIPS 2025 |
| ICLR 2025 × 3 | ICML 2024 × 2 | NeurIPS 2024 | ICLR 2024 | NAACL 2024 | ECAI / ISBI 2024 |


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2025</div><img src='images/UPME_pipeline-CR.png' alt="UPME" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[UPME: An Unsupervised Peer Review Framework for Multimodal Large Language Model Evaluation](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhang_UPME_An_Unsupervised_Peer_Review_Framework_for_Multimodal_Large_Language_CVPR_2025_paper.pdf)

**Qihui Zhang** \*, Munan Ning \*, Zheyuan Liu, Yanbo Wang, Jiayi Ye, Yue Huang, Shuo Yang, Xiao Chen, Yibing Song, Li Yuan (*: equal contribution)

[**Paper**](https://arxiv.org/pdf/2503.14941)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">NeurIPS 2026 Spotlight</div><img src='images/ReadItBack_teaser.jpg' alt="Read It Back" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Read It Back: Pretrained MLLMs Are Zero-Shot Reward Models for Text-to-Image Generation](https://arxiv.org/abs/2607.11886)

Runhui Huang, **Qihui Zhang**, Zhe Liu, Yu Gao, Jie Wu, Hengshuang Zhao

[**Project Page**](https://huangrh99.github.io/projects/SpectraReward/) | [**Code**](https://github.com/huangrh99/AlphaGRPO)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">AAAI 2026 Oral</div><img src='images/ASFT_pipeline.jpg' alt="AsFT" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[AsFT: Anchoring Safety During LLM Fine-Tuning Within Narrow Safety Basin](https://arxiv.org/abs/2506.08473)

Shuo Yang \*, **Qihui Zhang** \*, Yuyang Liu, Yue Huang, Xiaojun Jia, Kunpeng Ning, Jiayu Yao, Jigang Wang, Hailiang Dai, Yibing Song, Li Yuan (*: equal contribution)

[**Code**](https://github.com/PKU-YuanGroup/AsFT)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Technical Report</div><img src='images/Edit-R1.jpg' alt="UniWorld-V2" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[UniWorld-V2: Reinforce Image Editing with Diffusion Negative-aware Finetuning and MLLM Implicit Feedback](https://arxiv.org/abs/2510.16888)

Zongjian Li \*, Zheyuan Liu \*, **Qihui Zhang** \*, Bin Lin \*, Shenghai Yuan, Zhiyuan Yan, Yang Ye, Wangbo Yu, Yuwei Niu, Li Yuan (*: equal contribution)

[**Model Weights**](https://huggingface.co/collections/chestnutlzj/edit-r1-68dc3ecce74f5d37314d59f4) | [**Code**](https://github.com/PKU-YuanGroup/UniWorld-V2)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">NeurIPS 2024</div><img src='images/Honesty1_architecture.png' alt="HonestLLM" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[HonestLLM: Toward an Honest and Helpful Large Language Model](https://arxiv.org/pdf/2406.00380)

Chujie Gao \*, **Qihui Zhang** \*, Dongping Chen \*, Siyuan Wu \*, Yue Huang, Zhengyan Fu, Yao Wan, Xiangliang Zhang, Lichao Sun (*: equal contribution)

[**Dataset & Code**](https://github.com/Flossiee/HonestyLLM)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">NAACL 2024 Findings</div><img src='images/MixSet_generation.png' alt="LLM-as-a-Coauthor" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[LLM-as-a-Coauthor: Can Mixed Human-Written and Machine-Generated Text Be Detected?](https://aclanthology.org/2024.findings-naacl.29.pdf)

**Qihui Zhang** \*, Chujie Gao \*, Dongping Chen \*, Yue Huang, Yao Wan, Lichao Sun (*: equal contribution)

[**Dataset & Code**](https://github.com/Dongping-Chen/MixSet) | [**Website**](https://llm-coauthor.github.io/)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICML 2024 (Oral)</div><img src='images/mllm-judgev2.jpg' alt="MLLM-as-a-Judge" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[MLLM-as-a-Judge: Assessing Multimodal LLM-as-a-Judge with Vision-Language Benchmark](https://arxiv.org/abs/2402.04788)

Dongping Chen \*, Ruoxi Chen \*, Shilin Zhang \*, Yinuo Liu \*, Yaochen Wang \*, Huichi Zhou \*, **Qihui Zhang** \*, Pan Zhou, Yao Wan, Lichao Sun (*: equal contribution)

[**Code**](https://github.com/Dongping-Chen/MLLM-Judge) | [**Website**](https://mllm-judge.github.io/) | [**Dataset**](https://huggingface.co/datasets/shuaishuaicdp/MLLM-Judge)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICML 2024</div><img src='images/trustllm.png' alt="TrustLLM" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[TrustLLM: Trustworthiness in Large Language Models](https://proceedings.mlr.press/v235/huang24x.html)

Yue Huang \*, Lichao Sun \*, Haoran Wang \*, Siyuan Wu \*, **Qihui Zhang** \*, Chujie Gao \*, Yixin Huang, Wenhan Lyu, Yixuan Zhang, Xiner Li, Zhengliang Liu, Yixin Liu, Yijue Wang, Zhikun Zhang, Bhavya Kailkhura, Caiming Xiong, et al. (*: major contribution)

[**Toolkit & Code**](https://github.com/HowieHwong/TrustLLM) | [**Website**](https://trustllmbenchmark.github.io/TrustLLM-Website/)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2026</div><img src='images/TrustGen_overview.jpg' alt="TrustGen" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[TrustGen: A Platform of Dynamic Benchmarking on the Trustworthiness of Generative Foundation Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/635a38ee326fb046c83f7c7d7eecf1e2-Abstract-Conference.html)

Yue Huang \*, Chujie Gao \*, Siyuan Wu \*, Haoran Wang \*, Xiangqi Wang \*, Jiayi Ye \*, Yujun Zhou \*, Yanbo Wang \*, Jiawen Shi \*, **Qihui Zhang** \*, Han Bao, Zhaoyi Liu, Yuan Li, Tianrui Guan, Dongping Chen, Lichao Sun, Pin-Yu Chen, Bo Li, Dawn Song, Xiangliang Zhang, et al. (*: major contribution)

[**Toolkit & Code**](https://github.com/TrustGen/TrustEval-toolkit) | [**Website**](https://trustgen.github.io/)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">AAAI 2026</div><img src='images/REACT_LLM_pipeline.jpg' alt="REACT-LLM" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[REACT-LLM: A Benchmark for Evaluating LLM Integration with Causal Features in Clinical Prognostic Tasks](https://ojs.aaai.org/index.php/AAAI/article/view/39839)

Linna Wang \*, Zhixuan You \*, **Qihui Zhang** \*, Jiunan Wen, Ji Shi, Yimin Chen, Yusen Wang, Fanqi Ding, Ziliang Feng, Li Lu (*: equal contribution)

[**Code**](https://github.com/LinnaWang-Lena/REACT_LLM) | [**arXiv**](https://arxiv.org/abs/2511.07127)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICML 2026</div><img src='images/Clipping_Bottleneck_nsr.jpg' alt="Clipping Bottleneck" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Clipping Bottleneck: Stabilizing RLVR via Stochastic Recovery of Near-Boundary Signals](https://arxiv.org/abs/2605.22703)

Shuo Yang, Jinda Lu, Chiyu Ma, Kexin Huang, Haoming Meng, **Qihui Zhang**, Yuyang Liu, Bolin Ding, Guoyin Wang, Li Yuan, Jingren Zhou

[**Code**](https://github.com/qwenpilot/NSR) | [**Project Page**](https://qwen-pilot.notion.site/nsr)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">NeurIPS 2025</div><img src='images/Pipeline_shuo_v2_page-0001.jpg' alt="CoT-lized Diffusion" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[CoT-lized Diffusion: Let's Reinforce T2I Generation Step-by-step](https://arxiv.org/abs/2507.04451)

Zheyuan Liu, Munan Ning, **Qihui Zhang**, Shuo Yang, Zhongrui Wang, Yiwei Yang, Xianzhe Xu, Yibing Song, Weihua Chen, Fan Wang, Li Yuan

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2025</div><img src='images/llm-judge-bias.jpg' alt="Justice or Prejudice" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge](https://arxiv.org/abs/2410.02736)

Jiayi Ye, Yanbo Wang, Yue Huang, Dongping Chen, **Qihui Zhang**, Pin-Yu Chen, Nitesh V. Chawla, Xiangliang Zhang

[**Website**](https://llm-judge-bias.github.io/) | [**Paper**](https://openreview.net/pdf?id=3GTtZFiajM)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2025</div><img src='images/datagen.jpg' alt="DataGen" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[DataGen: Unified Synthetic Dataset Generation via Large Language Models](https://openreview.net/pdf?id=F5R0lG74Tu)

Siyuan Wu, Yue Huang, Chujie Gao, Dongping Chen, **Qihui Zhang**, Yao Wan, Tianyi Zhou, Xiangliang Zhang, Jianfeng Gao, Chaowei Xiao, Lichao Sun

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2025</div><img src='images/GUI.png' alt="GUI-World" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[GUI-World: A Dataset for GUI-oriented Multimodal LLM-based Agents](https://openreview.net/pdf?id=QarKTT5brZ)

Dongping Chen \*, Yue Huang \*, Siyuan Wu, Jingyu Tang, Liuyi Chen, Yilin Bai, Zhigang He, Chenlong Wang, Huichi Zhou, Yiqiang Li, Tianshuo Zhou, Yue Yu, Chujie Gao, **Qihui Zhang**, Yi Gui, Zhen Li, Yao Wan†, Pan Zhou†, Jianfeng Gao, Lichao Sun

[**Code**](https://github.com/Dongping-Chen/GUI-World) | [**Website**](https://gui-world.github.io)

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2024</div><img src='images/metatool_00.png' alt="MetaTool" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[MetaTool Benchmark for Large Language Models: Deciding Whether to Use Tools and Which to Use](https://openreview.net/forum?id=R0c2qtalgG)

Yue Huang, Jiawen Shi, Yuan Li, Chenrui Fan, Siyuan Wu, **Qihui Zhang**, Yixin Liu, Pan Zhou, Yao Wan, Neil Zhenqiang Gong, Lichao Sun

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECAI 2024</div><img src='images/ECAI-pipeline.jpg' alt="Cliff" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Cliff: Leveraging Ambiguous Samples for Enhanced Test-Time Adaptation](https://ebooks.iospress.nl/doi/10.3233/FAIA240544)

Xiao Chen \*, **Qihui Zhang** \*, Yan Wang (*: equal contribution)

</div>
</div>

- [Triplet-constraint Transformer with Multi-scale Refinement for Dose Prediction in Radiotherapy](https://arxiv.org/pdf/2402.04566)
  Lu Wen \*, **Qihui Zhang** \*, Zhenghao Feng, Yuanyuan Xu, Xiao Chen, Jiliu Zhou, Yan Wang <strong>ISBI 2024 (*: equal contribution)</strong>


<span class='anchor' id='honors'></span>
# 🎖 Honors and Awards

- *2024.10* National Scholarship.
- *2024.01* National College Computer Ability Challenge - **National First Prize**.
- *2024.07* Chinese Collegiate Computing Competition - **National Third Prize**.
- *2022.10* International "Internet +" College Student Innovation and Entrepreneurship Competition - **National Third Prize**.
- *2024.05* American College Mathematical Contest in Modeling - **International Honorable Mention**.
- *2024.05* National LanQiao Cup Algorithm Competition (Python Group) - **Provincial First Prize**.
- *2022.10* National College Student Mathematical Modeling Competition - **Provincial First Prize**.
- *2023.10* Undergraduate Honours Bachelor's Degree Program.
- *2022.09* Provincial Comprehensive Quality A-level Certificate.
- *2021.10* National Scholarship.


<span class='anchor' id='education'></span>
# 📖 Education
- *2025.09 - 2028.06 (expected)*, M.Sc. in Computer Science and Technology, School of ECE, **Peking University** (Advised by Prof. Li Yuan).
- *2025.06*, B.Eng. in Software Engineering, **Sichuan University** (GPA: 3.91/4.00, Top 2%; National Scholarship ×2; Exchange at NUS & Internship at LAIR, Lehigh University).


<span class='anchor' id='internships'></span>
# 💻 Internships
- Research Intern, **ByteDance Seed** — Multimodal Post-Training (*Seedream 5.0 Pro*, *Seedream 5.5* & *Seedance 2.5*: Reward Model, Verifier, RLHF).
- *2025.08 - 2025.10*, Research Intern, **Peking University & Rabbitpre AI Joint Lab** — Developed [UniWorld-V2 / Edit-R1](https://arxiv.org/abs/2510.16888) (Reward Modeling, Human Alignment Evaluation & Pipeline Optimization).
- *2024.08 - 2025.08*, Research Intern, Visual Technology Lab, Alibaba <a href='https://damo.alibaba.com/'>DAMO Academy</a> (Mentored by <a href='https://ybsong00.github.io'>Dr. Yibing Song</a>) — Image-Caption Alignment Evaluation, [Xunguang](https://xunguang.com/#/home) Automated Video Editing Evaluation & CLIP Video Editing Agent.


<span class='anchor' id='services'></span>
# 💬 Services
- Conference Reviewer for ICLR, ICML, NeurIPS, ACL
- Journal Reviewer for ACM Transactions on Information Systems (ACM TOIS)

<div style="max-width: 300px; margin: 2.5em auto 0.5em; text-align: center;">
  <script type="text/javascript" id="mapmyvisitors" src="https://mapmyvisitors.com/map.js?d=2oex5D8qKbBfWJUKlE7fKLMjNMnbSwuTVbAniKBUy8w&cl=ffffff&w=a"></script>
</div>
