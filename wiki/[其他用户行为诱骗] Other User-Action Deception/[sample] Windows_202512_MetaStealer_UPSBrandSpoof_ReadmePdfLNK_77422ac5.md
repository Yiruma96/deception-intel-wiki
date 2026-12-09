# [sample] Windows_202512_MetaStealer_UPSBrandSpoof_ReadmePdfLNK_77422ac5（MetaStealer 仿冒 UPS 物流域名双扩展名 LNK 投递器：正版官网掩护与静默安装链）

* **攻击类型**：其他用户行为诱骗（Windows ShellLink 物流品牌伪装、最小化控制台重定向与静默安装包投递 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2025-12-15 首次捕获（MalwareBazaar 收录，标签 `lnk, metastealer`） · 面向关注国际快递通知的 Windows 用户；具体受害地域、感染量及涉案金额原档案未披露 · 样本文件体积 `2,969` 字节
* **涉事软件与样本**：
  * **交付载体与伪装对象**：原档案记录原始交付文件名 `README.pdf.lnk`（Windows ShellLink `.lnk`，`2,969` 字节，魔数 `0x4c000000`，`ShowCommand=7` 最小化窗口）；冒充国际物流 **UPS**，快捷方式 `IconLocation` 指向 `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`（扩展数据块 `0xA0000007` 设为 `%ProgramFiles%\Microsoft\Edge\Application\msedge.exe`）
  * **执行重定向与构建指纹**：`RelativePath` 为 `..\..\..\Windows\System32\cmd.exe`，`WorkingDir` 为 `C:\Windows\System32`，`EnvironmentVariableDataBlock (0xA0000001)` 重定向至 `%comspec%`；`TrackerDataBlock (0xA0000003)` 暴露主机名 `desktop-gm3ka0f`（与 2025-10-29 仿 AnyDesk 变种 `7e842508` 同源）
  * **恶意家族**：`MetaStealer`（`MetaStealer-UPS-LNK`）
  * **关联网址与落盘路径（已去活）**：视觉掩护站 `hxxps://www[.]ups[.]com`；载荷下载源 `hxxps://upsinfo2025[.]com/download/dvmw[.]pdf` -> 落地临时路径 `%TEMP%\bosfortuy[.]ms`
  * **SHA-256**：`77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb`（加密归档 ZIP SHA-256：`56e1bebe3bffca7b227b71d9ed4ef3a2c96c75906d3aed6896d028506559f626`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer-UPS-LNK_77422ac543b9_77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer-UPS-LNK_77422ac543b93104.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：UPS 快递异常通知主题双扩展名 LNK 投递

* **行为序列与强迫交互**：
  1. 攻击者以 UPS 快递异常处理通知名义压缩投递原档案所载 `README.pdf.lnk`，借 `.pdf.lnk` 双扩展名与系统默认隐藏扩展名机制制造普通说明文档表象。
  2. 样本配置 Edge 浏览器路径图标并设置 `ShowCommand=7`（最小化无激活），诱导收件人双击查看运单详情。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之投递文件名与伪装外观】**
> * `"README.pdf.lnk"`（英语：“说明文档.pdf.lnk”，配合 Edge 浏览器关联图标呈现常规文档外观）

#### 阶段 2：借环境变量重定向拉起命令行并打开正版 UPS 官网掩护

* **行为序列与强迫交互**：
  1. 双击触发后，ShellLink 借助扩展数据块将目标重定向至 `%comspec%` 并沿 `System32` 相对路径调用本地命令解释器，在最小化窗口下连续执行预设指令流。
  2. 首个动作立即调用 Edge 打开正规 UPS 官网首页，利用真实官方网页渲染效果转移受害者注意力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：向仿冒物流域名拉取伪装 `.pdf` 载荷并静默安装

* **行为序列与强迫交互**：
  1. 掩护网页启动的同时，后端通过系统内置网络传输工具访问仿冒域名 `upsinfo2025[.]com`，下载以 `.pdf` 结尾伪装的远端包体并落盘为临时文件（规避基于静态扩展名的简单下载拦截）。
  2. 紧接着调用 Windows Installer 以无界面静默参数安装该临时包体，并在末尾主动结束命令窗口进程，全程不弹出任何密码框或安装向导。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：释放运行 `MetaStealer` 窃密载荷（基于原档案情报归因）

* **行为序列与强迫交互**：
  1. 依据原档案与样本来源池归属，静默安装阶段完成后释放并激活 `MetaStealer`，用于窃取浏览器保存凭据与支付卡信息。
  2. 静态边界说明：本地实样仅为 `2,969` 字节 `.lnk` 投递器，远端下载包体未随归档存储；实样内部不含任何假密码弹窗或网页登录框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ShellLink 伪装与多步执行架构锚点（提取自本地 `.lnk` 实样）**：
```text
Container       : Windows ShellLink (.lnk), 2,969 bytes, Magic 0x4c000000
LinkFlags/Show  : 0x42fb | ShowCommand=7 (SW_SHOWMINNOACTIVE)
Masquerade Icon : %ProgramFiles%\Microsoft\Edge\Application\msedge.exe
Target Redirect : ExtraBlock 0xA0000001 -> %comspec% | RelativePath ..\..\..\Windows\System32\cmd.exe
Decoy / Payload : hxxps://www[.]ups[.]com (视觉掩护) -> hxxps://upsinfo2025[.]com/download/dvmw[.]pdf -> %TEMP%\bosfortuy[.]ms
Build Telemetry : TrackerDataBlock 0xA0000003 -> desktop-gm3ka0f
```
* **对抗原理与防御缓解**：
  * **核心对抗机制（Initial Access / Execution / Defense Evasion）**：通过“Edge 图标双扩展名诱饵 + 正版官网前台掩护 + 非典型后缀（`.pdf`）下载转静默 MSI 安装”，分离用户感知界面与后台加载链路。
  * **防御缓解措施**：严格拦截经外网或压缩包投递的 `.lnk` 调用 `%comspec%` / 命令解释器；监控浏览器掩护拉起同时伴随非常规扩展名文件落地至 `%TEMP%` 并触发静默安装器的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态分析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb/](https://bazaar.abuse.ch/sample/77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb/)
  * **SHA-256**：`77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb`（加密归档 ZIP SHA-256：`56e1bebe3bffca7b227b71d9ed4ef3a2c96c75906d3aed6896d028506559f626`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer-UPS-LNK_77422ac543b9_77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer-UPS-LNK_77422ac543b93104.lnk`
  * **关联本地历史归档路径**：[77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/77422ac543b93104/77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.lnk)；[77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.zip)
