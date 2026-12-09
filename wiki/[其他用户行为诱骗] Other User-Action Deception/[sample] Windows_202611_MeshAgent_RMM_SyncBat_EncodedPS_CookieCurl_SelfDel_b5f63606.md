# [sample] Windows 2026-11 MeshAgent 伪装同步批处理 Sync.bat 样本（Base64 PowerShell 与门控下载延时自删 · b5f63606）

* **攻击类型**：其他用户行为诱骗（伪装同步工具批处理投递与门控远程脚本下载执行 · 初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2026-11-15 首次捕获（MalwareBazaar 归档） · 面向 Windows 终端；原始档案未披露具体受害国家、感染规模或涉案金额
* **涉事软件与样本**：原始投递名 `Sync.bat`（冒充系统或云盘同步工具；`3,791` 字节，3 行批处理内嵌 UTF-16LE Base64 PowerShell 指令） · 家族归属 `MeshAgent-RMM-Abuse`（MalwareBazaar 标签：`bat, MeshAgent`） · 远程下载中继（已去活）：`hxxps://deskrelay[.]net/downloads/install[.]ps1`、`hxxps://relay[.]deskrelay[.]net/downloads/install[.]ps1` · 反分析门控请求头标识：`User-Agent: RelaySetup/1.0 (Windows; x64)`、`Referer: hxxps://deskrelay[.]net/downloads`、`Cookie: dr_dl=82f6a1267e29834c86691186ee1841a6` · 样本 SHA-256：`b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6`（原始归档 ZIP SHA-256：`b384d22d50ee6f174922933a681273debd858f64887f8c1d8d105fa8b156e3bf`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MeshAgent-RMM-Abuse_b5f636069e9f_b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MeshAgent-RMM-Abuse_b5f636069e9fdffb.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装同步工具 `Sync.bat` 诱导运行

* **行为序列与强迫交互**：
  1. 攻击者以常规运维或同步脚本名称 `Sync.bat` 包装 3.7 KB 批处理加载器，诱导用户在无防备状态下双击或按指引运行。
  2. 脚本首行关闭回显后，立即通过 `start ""` 拉起绕过执行策略且窗口完全隐藏的 PowerShell 进程，直接执行内嵌 UTF-16LE Base64 编码指令（全过程无任何用户交互弹窗或权限诱导提示）。
* **真实诱骗原话 / 界面文案**：原文未披露投递社工文案或独立对话框话术（诱饵伪装体现于原档案记录的投递文件名 `"Sync.bat"`）。

#### 阶段 2：定制 HTTP 门控头下载二阶段安装脚本

* **行为序列与强迫交互**：
  1. 解码后的 19 行 PowerShell 脚本开启静默错误处理与 TLS 1.2 协议支持，并在 `%TEMP%` 目录下生成以 `dr-<GUID>.ps1` 命名的随机临时脚本路径。
  2. 为规避自动化爬虫与沙箱空探针拦截，脚本调用系统内置 `System32\curl.exe` 并强制绑定定制 `User-Agent`、`Referer` 与 `Cookie` 校验令牌，依次尝试从双备份域名 `deskrelay[.]net` 与 `relay[.]deskrelay[.]net` 下载二阶段脚本。
  3. 若系统缺少 `curl.exe` 或拉取文件体积不足 `3,000` 字节，脚本自动回退至 `Invoke-WebRequest` 携带同等 `WebRequestSession` Cookie 重试下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默部署远控与 240 秒延时自删擦痕

* **行为序列与强迫交互**：
  1. 当验证临时文件体积达标（`>= 3000` 字节）后，脚本以隐藏窗口方式拉起下载的二阶段 `.ps1` 完成 `MeshAgent` 远控代理部署。
  2. 紧接着派生隐藏 `cmd.exe` 进程执行 `ping -n 240 127.0.0.1` 延时约 4 分钟，随后强制静默删除 `%TEMP%` 下的临时安装脚本，抹除本地落盘痕迹以对抗事后取证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **编码加载链与去活遥测结构（核验自本地实样 `b5f63606...bat`，3,791 字节）**：

```text
BAT Wrapper   : @echo off -> hidden PowerShell launcher with UTF-16LE Base64 payload
Relay Targets : hxxps://deskrelay[.]net/downloads/install[.]ps1
                hxxps://relay[.]deskrelay[.]net/downloads/install[.]ps1 (defanged)
Gate Headers  : UA="RelaySetup/1.0 (Windows; x64)" | Referer="hxxps://deskrelay[.]net/downloads"
                Cookie="dr_dl=82f6a1267e29834c86691186ee1841a6"
Download Flow : System32\curl.exe (retry/timeout flags) -> fallback Invoke-WebRequest
Cleanup Flow  : Temp file %TEMP%\dr-<GUID>.ps1 (>=3000B) -> hidden run + ~240s ping delay self-delete
```

* **对抗机制与防御缓解**：
  * **核心机理（执行 / 防御规避）**：通过批处理包装 Base64 PowerShell 绕过基础静态 URL 提取，利用服务端多因子 HTTP 校验头（UA/Referer/Cookie）限制分析环境复现，并借助延时自删除降低落地文件留存窗口。
  * **防御缓解措施**：静态检测需对脚本内 `-EncodedCommand` 参数做自动 UTF-16LE Base64 解码后再匹配外部下载地址；终端防护应对非交互式批处理派生隐藏 PowerShell 并调用 `curl.exe` 下载 `.ps1` 至临时目录后执行延时自删的行为组合实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样解码核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6`）：[https://bazaar.abuse.ch/sample/b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6/](https://bazaar.abuse.ch/sample/b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6/)
  * 样本与归档校验：解包实样 SHA-256 `b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6`（`3,791` 字节）；原始加密归档 ZIP SHA-256 `b384d22d50ee6f174922933a681273debd858f64887f8c1d8d105fa8b156e3bf`（`1,877` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MeshAgent-RMM-Abuse_b5f636069e9f_b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MeshAgent-RMM-Abuse_b5f636069e9fdffb.bat`
