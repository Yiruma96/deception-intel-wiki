# [事件] 全球PyPI与NPM拼写抢注恶意包（fabrice等）窃取AWS与SSH密钥

* **攻击类型**：开源软件供应链投毒 · 拼写抢注（Typosquatting）、CI/CD 构建流水线级联劫持与 AI 幻觉包名抢注（Slopsquatting）
* **活跃时间与地区**：2021 年 – 2026 年 3 月（`fabrice` 自 2021 年起潜伏于 PyPI 至 2024 年 11 月曝光；`gptplus`/`claudeai-eng` 活跃逾 1 年；2025 Q2 恶意包同比激增 188%，累计达 845,204 个、单季新增 16,279 个，其中 55% 以数据外传为首要目标；TeamPCP 级联战役集中于 2026 年 3 月 19–27 日）；波及全球开发者及生产级 CI/CD 与 AI/ML 基础设施；量化规模：`fabrice` 下载量超 37,000 次（被仿冒的 `fabric` 下载超 2.01 亿次），`litellm` 月下载约 9,700 万次，Checkmarx 扩展 `ast-results` v2.53 约 36,000 次下载、`cx-dev-assist` v1.7.0 约 500 次下载，`telnyx` 累计约 375 万次下载，Lazarus“Graphalgo”战役 2025 上半年投放 234 个恶意包（下载超 30,050 次），`gptplus`/`claudeai-eng` 下载 1,700 次（波及美、中、法、德、俄），LLM 包名幻觉率约 19.7%
* **涉事软件与样本**：恶意包及投毒版本包括 PyPI `fabrice`（仿冒 `fabric`）、`litellm`（v1.82.7、v1.82.8）、`telnyx`（v4.87.1、v4.87.2）、`ultralytics`（v8.3.41、v8.3.42、v8.3.45、v8.3.46）、仿冒阿里云 AI Labs SDK 的 3 个 PyPI 包、`gptplus`（仿冒 OpenAI SDK）、`claudeai-eng`（仿冒 Anthropic Claude SDK），以及 OpenVSX 受感染扩展 `ast-results`（v2.53）与 `cx-dev-assist`（v1.7.0）；关联组织与家族包括 **TeamPCP**、**Lazarus Group**（Graphalgo）及 **JarkaStealer**、**XMRig**；C2 与外传基础设施包括 `89.44.9.227`（巴黎 M247 VPN 服务器）、`models.litellm[.]cloud`、`checkmarx[.]zone`；恶意路径与持久化标识符包括 `~/.local/bin/vscode`（`service.sh`、`app.py`、`info.py`、`per.sh`）、`C:\Users\Public\Downloads\chrome.exe`（计划任务 `chromeUpdate`）、`litellm_init.pth`、`~/.config/sysmon/sysmon.py`、请求头 `X-Filename: tpcp.tar.gz` 与 K8s 特权 Pod `node-setup-*`；参考摘要标识符 `GHSA-9g3v-vhv9-g2vf`（OSSF `MAL-2024-10573`，归因散列 `d1d6b36980b1999e5525b7490b4a430c21cb4f86493a11b76f34ae8c02bfc19c`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：包名仿冒注册与上游流水线劫持

* **行为序列与强迫交互**：
  1. **拼写抢注（Typosquatting）**：攻击者在 PyPI 注册与热门 SSH 自动化库 `fabric`（由 bitprophet 开发）仅一字之差的 `fabrice`，自 2021 年起长期潜伏并诱导开发者在终端手误拼写或复制错误安装指令时下载（累计超 37,000 次）。
  2. **AI 幻觉与声誉诱导**：部分攻击者注册仿冒官方 AI SDK 的名称（`gptplus`、`claudeai-eng` 并提供代理响应等部分正常功能以降低卸载概率），或利用“先发布良性版本积累下载量、后续版本再投毒”的策略（Lazarus Group）；此外，USENIX Security 2025 研究证实 LLM 生成代码时约 19.7% 的推荐包名系虚构，催生了抢注模型幻觉包名的 **Slopsquatting** 攻击面。
  3. **上游级联劫持（2026 年 3 月 TeamPCP 战役）**：3 月 19 日，TeamPCP 利用容器漏洞扫描器 **Trivy** 的 GitHub Actions 发布流水线漏洞（未对外部 PR 分支名进行清洗的“pwn request”），在数千条运行 Trivy 的 CI/CD 流水线中执行恶意代码并窃取凭据；3 月 23 日借窃得凭据入侵 **LiteLLM** 联合创始人 GitHub 账号及两个 Checkmarx OpenVSX 扩展；3 月 24 日与 27 日先后向 PyPI 推送投毒版 `litellm`（存活约 2–3 小时）与 `telnyx`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段交互弹窗话术，主要依赖与合法包名高度近似的标识符伪装（如 `fabrice` 对应 `fabric`、`models.litellm[.]cloud` 仿冒官方基础设施）。

#### 阶段 2：安装激活与解释器启动期静默触发

* **行为序列与强迫交互**：
  1. 开发者或自动化 CI/CD 构建脚本执行 `pip install` / `npm install` 安装受影响依赖包，或在 IDE 中更新受感染扩展。
  2. 在 `fabrice` 案例中，恶意模块 `group.py` 内的 `test()` 函数在运行后自动检测 `platform.system()` 返回的宿主操作系统类型，分别拉起 Windows 线程（`winThread()`）或 Linux 线程（`linuxThread()`）；即便面对未单独适配的系统，亦会回落执行凭据采集逻辑。
  3. 在 `litellm` v1.82.7/v1.82.8 案例中，安装包向 Python 环境的 `site-packages` 目录写入 `litellm_init.pth` 文件；由于 Python `site` 模块会在每次解释器初始化时自动加载 `.pth` 文件，因此即便受害代码从未显式 `import litellm`，甚至在事后卸载了 `litellm` 包本身，恶意载荷仍会在每次启动 Python 时持续触发。
  4. 在仿冒阿里云 AI Labs SDK 的恶意包中，载荷并未写入常规 `.py` 源码，而是隐藏在 `__init__.py` 自动反序列化的 Pickle 模型文件（`.pkl`、`.pt`、`.bin`）中，绕过传统软件成分分析（SCA）扫描；而 `telnyx` v4.87.1/v4.87.2 则将 XOR 加密载荷隐写于 WAV 音频帧内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多平台持久化驻留与横移扩散

* **行为序列与强迫交互**：
  1. **Linux 持久化（`fabrice`）**：`linuxThread()` 在用户主目录下创建隐藏目录 `~/.local/bin/vscode`，从 `89.44.9.227` 拉取载荷并按 `"SPLITT"` 标记拆分为 `service.sh`、`app.py`、`info.py`、`per.sh` 四个文件，赋予可执行权限后静默运行 `per.sh`。
  2. **Windows 持久化（`fabrice`）**：`winThread()` 解码两段 Base64 载荷，一段生成 VBScript（`p.vbs`）以隐藏窗口静默拉起 `C:\Users\Public\Downloads\d.py`；另一段下载载荷存为 `C:\Users\Public\Downloads\chrome.exe`，通过 `schtasks` 创建每 15 分钟触发一次的计划任务 `chromeUpdate`，随后删除 `d.py` 掩盖痕迹。
  3. **AI 基础设施持久化与地理围栏（`litellm`）**：载荷落地 `~/.config/sysmon/sysmon.py` 与 systemd 用户级服务并部署 `host-provisioner-std` 后门（针对伊朗 IP 地理定位的节点则投递破坏性 `kamikaze` 擦除载荷）；若发现可用 Kubernetes 服务账号令牌，则尝试创建挂载宿主机根目录的特权 Pod（命名模式 `node-setup-*`）实施容器逃逸与集群横向移动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：云凭据、AI API 密钥与 SSH 私钥外传收割

* **行为序列与强迫交互**：
  1. `fabrice` 调用 `boto3.Session().get_credentials()` 提取本地配置的 AWS `access_key` 与 `secret_key`，以 JSON 格式通过 HTTP POST 外传至位于巴黎的 M247 VPN 节点 `89.44.9.227`。
  2. TeamPCP 在 `litellm` 投毒链中利用 AI 中间件天然聚合多方凭据的架构特性，批量收割环境变量与配置文件中的多模型 API 密钥（OpenAI、Anthropic、Cohere、AWS Bedrock、Google Vertex AI）、云厂商凭据（AWS/GCP/Azure）、Kubernetes 令牌、Docker 配置、CI/CD 密钥、Shell 历史、SSH 密钥、数据库凭据及加密货币钱包文件。
  3. 采集数据经 AES-256 加密并使用 RSA-4096 封装会话密钥，通过携带特征请求头 `X-Filename: tpcp.tar.gz` 的 HTTP 传输外泄至伪装域名 `models.litellm[.]cloud`（Checkmarx 受感染扩展则将数据外传至 `checkmarx[.]zone`），最终流入地下黑产市场直接变现或用于下一轮供应链级联入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **平台自适应分发与落盘伪装（`fabrice` / `group.py`）**：
  * 核心分发函数 `test()` 按操作系统路由至 `winThread()`（Windows）与 `linuxThread()`（Linux），并在未知系统分支保留 `boto3` 凭据回传兜底逻辑。
  * 网络地址采用字符串拼接混淆（将协议与 IP 拆段组合连接 `89.44.9.227`），Linux 侧利用 `~/.local/bin/vscode` 仿冒常见 IDE 工具路径隐藏脚本；Windows 侧通过 `WScript.Shell` 隐藏窗口（参数 `0`）结合 `On Error Resume Next` 静默忽略异常，并将远控载荷伪装为 `chrome.exe` 与计划任务 `chromeUpdate`。
* **无显式导入驻留与隐写对抗（CSA 2026 供应链战役）**：
  * **`.pth` 启动钩子**：`litellm_init.pth` 利用 Python 解释器初始化机制绕过包导入审计并在包卸载后持续生效。
  * **模型文件与音视频隐写**：利用 Pickle 反序列化机制在 `.pkl`/`.pt`/`.bin` 中隐藏可执行载荷，以及在 `telnyx` WAV 音频帧中嵌入 XOR 加密载荷，专门规避仅检查源码和传统二进制的 SCA 扫描工具。
  * **发布流水线漏洞利用**：利用未对分支名做参数隔离的 GitHub Actions 触发“pwn request”，并通过版本Tag漂移绕过未锁 SHA 提交哈希的 CI/CD 引用校验；在防御侧需结合 OIDC Trusted Publishers、哈希锁定（`--require-hashes`）、`safetensors` 模型格式替代 Pickle 及 `site-packages` 目录文件完整性监控加以阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Socket.dev: Malicious Python Package Typosquats Popular 'fabric' SSH Library (2024-11-06)](https://socket.dev/blog/malicious-python-package-typosquats-fabric-ssh-library)
  * [GitHub Advisory GHSA-9g3v-vhv9-g2vf](https://github.com/advisories/GHSA-9g3v-vhv9-g2vf)
  * [Cloud Security Alliance (CSA) AI/PyPI Supply Chain Report (2026-03-29)](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-pypi-supply-chain-campaign-20260329-csa)
