# [sample] WinLNK_AsyncRAT_2026Dec_GZipMemStream_c6fc144b（2026-12-03 地缘文档诱饵 Libya Russia PDF names 2026.lnk：内联 GZip 内存流与远端托管加载实样）

* **攻击类型**：其他用户行为诱骗（地缘文档 LNK 诱饵与内存流无文件加载 · Initial Access / Execution） · 借敏感 PDF 文档主题命名诱导双击快捷方式，在隐藏 PowerShell 窗口中解压内联 GZip 流并拉取远端托管载荷实施反射加载
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档） · 面向关注地缘政治议题的目标用户；具体受害地域、感染规模与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与 ShellLink 结构**：原始交付文件名 `Libya Russia PDF names 2026.lnk`（Windows 快捷方式，体积 `2,759` 字节；`ShowCommand=7` 最小化非激活窗口、`IconIndex=1`、`TargetFileSize=495,616`）
  * **恶意家族与归类**：`AsyncRAT`（MalwareBazaar 归档分类；本地 `.lnk` 解压后的二阶段脚本直接从云端拉取外部程序集并反射执行，未内置 RAT 主体字节）
  * **远端托管端点（已去活）**：`hxxps://pixeldrain[.]com/api/filesystem/HBwLcveq`（内联 GZip 载荷解压后指向的远端二进制存储地址）
  * **构建机环境痕迹**：ShellLink 追踪块记录主机名 `desktop-ub3tsue` 与 SID `S-1-5-21-2972785112-4108538277-797046984-1000`
  * **SHA-256**：`c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT_c6fc144bd337_c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT_c6fc144bd337e804.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：地缘政治 PDF 诱饵快捷方式投递

* **行为序列与强迫交互**：
  1. 攻击者以具有时政关注度的文件名 `Libya Russia PDF names 2026.lnk` 投递恶意快捷方式，诱使目标用户在桌面或下载目录双击打开。
  2. 快捷方式配置 `ShowCommand=7` 与系统 PowerShell 隐藏窗口参数，确保触发时不向用户展示交互控制台窗口。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件或消息正文的话术内容（本地 `.lnk` 二进制内不含界面弹窗文本）。

#### 阶段 2：内联 GZip 内存流无文件解压展开

* **行为序列与强迫交互**：
  1. 受害者双击后，系统通过相对路径拉起 `powershell.exe` 并加载命令行中内联的 `H4sI...` Base64 字符串（对应标准 GZip 魔数 `1F 8B 08`）。
  2. 脚本依托内存流与压缩流接口在纯内存中完成 `598` 字节二阶段脚本的解压与动态求值，整个一阶段解压过程无须将二阶段脚本写入磁盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：云端文件托管下载与内存反射加载边界

* **行为序列与强迫交互**：
  1. 解压后的二阶段脚本直接向合法第三方文件托管接口 `hxxps://pixeldrain[.]com/api/filesystem/HBwLcveq` 发起拉取，并通过 `.NET` 程序集内存反射加载接口直接载入执行远控载荷（据 MalwareBazaar 归类为 `AsyncRAT`）。
  2. 静态分析边界说明：当前单包仅包含内联 GZip 引导流与托管下载端点，远端托管的 `.NET` 程序集及后续 C2 通信配置需结合远端样本或沙箱抓包确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ShellLink 结构与 GZip 内存流指纹锚点**：
  * 样本为标准 `2,759` 字节 ShellLink 实体，明文字节内直接包含无文件压缩载荷头与解压后的云端拉取目标：
```text
ShellLink 头部指标: Magic=4c00000001140200 | ShowCommand=7 (SW_SHOWMINNOACTIVE) | IconIndex=1
内联压缩头签名: $s='H4sIAAAAAAAEAJWSy07...' (Base64-encoded GZip, Magic=1f8b08)
解压后目标端点 (598 B, 已去活): hxxps://pixeldrain[.]com/api/filesystem/HBwLcveq -> 内存反射 Load
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：在快捷方式参数内联 GZip 压缩流避开静态 URL 检测，同时借合法云端存储服务托管二阶段程序集并以内存反射加载规避二进制落盘查杀。
  * **防御缓解措施**：检测并阻断 `.lnk` 派生隐藏窗口 `powershell.exe` 且命令行携带 `H4sI` 等 Base64 压缩流及 `GZipStream`/`MemoryStream` 内存执行原语的行为；对非办公软件发起的高危云盘直链二进制拉取加强行为审计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原样本档案与本地归档实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4`）：[https://bazaar.abuse.ch/sample/c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4/](https://bazaar.abuse.ch/sample/c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT_c6fc144bd337_c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT_c6fc144bd337e804.lnk`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c6fc144bd337e804\c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.lnk`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.zip`（解压密码 `infected`）
