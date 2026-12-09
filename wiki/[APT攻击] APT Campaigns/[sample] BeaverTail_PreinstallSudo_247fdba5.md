# [sample] BeaverTail 朝鲜 Contagious Interview .pkg preinstall 脚本窃取缓存口令并提权实样（247fdba5）

* **攻击类型**：APT 定向社会工程与安装器投递 · macOS `.pkg` 预安装脚本窃取本地缓存系统口令及二阶段载荷静默提权落地（BeaverTail）
* **活跃时间与地区**：2025-09-11（MalwareBazaar 捕获） · 朝鲜 DPRK Contagious Interview 行动（全球研发与 Web3 从业人员定向投递） · 原文未披露具体发案数与感染规模
* **涉事软件与样本**：
  * **恶意家族 / 平台**：`BeaverTail`（朝鲜 `Contagious Interview` / `FlexibleFerret` 行动链） / macOS
  * **原始样本形态**：`.pkg` 内置预安装脚本 `preinstall`（`404` 字节明文 bash 脚本）
  * **本地凭据靶点与外传端点**：读取前序阶段写入的用户主目录隐藏文件 `~/.myvars`（环境变量 `$MY_PASWOR`），外传至硬编码 IP 端口 `hxxp://172[.]86[.]93[.]139:3000/pawr/`
  * **二阶段托管载荷**：从 GitHub 仓库 `hxxps://raw[.]githubusercontent[.]com/RominaMabelRamirez/dify/refs/heads/bai/api/downx64.sh`（借开源 AI 框架 `dify` 命名掩护，以 User-Agent `206` 请求）下载落盘至 `/var/tmp/downx64.sh`
  * **SHA-256**：`247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/BeaverTail_247fdba5fbfd_247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/BeaverTail_247fdba5fbfd076d.sh`（关联档案库：[247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.sh](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/247fdba5fbfd076d/247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.sh)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假面试/视频修复 .pkg 投递与前置口令缓存（同族上下文）

* **行为序列与强迫交互**：
  1. 在朝鲜 `Contagious Interview` 定向攻击链中，攻击者通过虚假招聘面试或视频组件修复报错，诱导目标用户下载运行伪装 `.pkg` 安装包，并在前置假密码弹窗环节诱骗用户输入管理员口令写入 `~/.myvars`。
  2. 用户在 macOS 系统安装器（Installer）中完成授权后，安装包自动触发内部仅 404 字节的 `preinstall` 预安装脚本静默运行，整个脚本自身不含任何面向用户的弹窗或图形界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地 404 字节脚本实样内不包含任何 UI 密码弹窗或诱导文案）。

#### 阶段 2：静默读取本地缓存口令并 Base64 外传

* **行为序列与强迫交互**：
  1. 预安装脚本首步加载用户主目录隐藏环境文件 `~/.myvars`，从中直接读取前序假密码弹窗采集并缓存的明文系统口令变量 `$MY_PASWOR`。
  2. 脚本将 `$MY_PASWOR` 进行 Base64 编码，随后通过 HTTP POST（`Content-Type: text/plain`）静默回传至硬编码 C2 地址 `hxxp://172[.]86[.]93[.]139:3000/pawr/`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默执行，无可见界面）。

#### 阶段 3：伪装代码托管拉取二阶段脚本并免交互高权限启动

* **行为序列与强迫交互**：
  1. 脚本以特定 User-Agent `206` 向 GitHub 公开仓库路径 `hxxps://raw[.]githubusercontent[.]com/RominaMabelRamirez/dify/refs/heads/bai/api/downx64.sh` 发起请求，借助热门开源 AI 框架 `dify` 名称进行流量与路径掩护，并将二阶段脚本写入 `/var/tmp/downx64.sh`。
  2. 攻击者复用此前窃得的 `$MY_PASWOR`，通过标准输入管道传入非交互式 `sudo` 提权模式为二阶段脚本赋予可执行权限并在后台以高权限启动执行，全程不再弹出任何系统提权确认窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默执行，无可见界面）。

---

### 真实样本静态逆向与代码对抗特征

* **精简明文预安装脚本结构（实样 `247fdba5...sh`，404 字节）**：
  * **缓存凭据复用链**：利用 `.pkg` 安装流程触发明文 bash 脚本，通过加载 `~/.myvars` 环境变量 `$MY_PASWOR` 衔接前序假弹窗采集链，实现口令的跨阶段持久化复用与 Base64 编码外传。
  * **受信任代码托管掩护与定制头**：二阶段载荷托管于 `raw[.]githubusercontent[.]com` 并借 `dify` 仓库路径伪装正常开发流量，配合自定义 User-Agent `206` 与 `/var/tmp/` 临时目录落地规避常规路径监控。
  * **无交互提权与分析边界**：通过管道向 `sudo` 标准输入喂入窃取口令完成高权限赋予与后台运行；本 404 字节脚本仅为一级静默窃密投递器，不含 UI 密码框字节，后续二阶段 `downx64.sh` 具体载荷行为需结合远端脚本进一步核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇依据原样本归档记录及本地实样静态核验整理，关联母页 `wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md`）
* **真实下载样本**：
  * 来源：MalwareBazaar（首次捕获：`2025-09-11`） · SHA-256：`247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/BeaverTail_247fdba5fbfd_247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/BeaverTail_247fdba5fbfd076d.sh`
  * 本地档案库路径：[247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.sh](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/247fdba5fbfd076d/247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.sh)（原始加密归档：[247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/247fdba5fbfd076d/247fdba5fbfd076d9c530d937406aa097d6794b9af26bfc64bf6ea765ed51a50.zip)，密码 `infected`）
