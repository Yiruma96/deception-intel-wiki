# [APT] APT35假冒记者采访与学术会议实时窃取邮箱凭据及MFA验证码

* **攻击类型**：密码框诱导 / 鱼叉式社工钓鱼（Spear-Phishing）、邮箱与 MFA 实时凭据窃取及定制后门投递
* **活跃时间与地区**：2023 年 11 月起观测到新一轮行动（Microsoft 于 2024 年 1 月 17 日披露；Certfa Lab 此前持续追踪该组织“假采访”战术） · 比利时、法国、加沙、以色列、英国、美国（主要针对欧美及中东高校、智库与媒体机构） · 针对高校与研究机构中研究以色列—哈马斯战争及中东事务的知名学者、教授、记者与政策研究人员开展定向高投入渗透
* **涉事软件与样本**：威胁行为体 `Mint Sandstorm`（`PHOSPHORUS` / `APT35` / `Charming Kitten`，与伊朗伊斯兰革命卫队 IRGC 关联） · 恶意投递域名 `cloud-document-edit[.]onrender[.]com`、`east-healthy-dress[.]glitch[.]me`、`coral-polydactyl-dragonfruit[.]glitch[.]me`、`kwhfibejjyxregxmnpcs[.]supabase[.]co`、`epibvgvoszemkwjnplyc[.]supabase[.]co`、`ndrrftqrlblfecpupppp[.]supabase[.]co` · 载荷文件与后门：`MediaPl.dll`（`SHA-256: f2dec56acef275a0e987844e98afcc44bf8b83b4661e83f89c6a2a72c5811d5f`，伪装为 Windows Media Player，Microsoft Defender 检出为 `Backdoor:Win64/Eyeglass.A`）、`MischiefTut`（PowerShell 后门，检出为 `Behavior:Win32/MischiefTut`）、`Persistence.vbs`、`a.vbs`、重命名版合法工具 `NirCmd`、双扩展名快捷方式 `.pdf.lnk`、日志外传文件 `documentLoger.txt`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与长期信任建立（零恶意载荷的个性化社工破冰）

* **行为序列与强迫交互**：
  1. 攻击者伪装成知名新闻机构记者、学者或智库专家，使用仿冒目标记者个人邮箱的欺骗性地址，或直接利用**已被攻陷的真实合法邮箱账号**向目标发送初始联系邮件。
  2. 首轮及早期多轮沟通邮件中**完全不包含任何恶意链接或附件**（规避传统邮件安全检测与用户戒备），以围绕“以色列—哈马斯战争”撰稿征求专家观点、邀请参与学术会议或媒体验证采访为由展开自然对话，耐心与受害者建立信任关系。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Microsoft 与 Certfa Lab 披露）】**
> * 攻击者冒充知名媒体记者或学术会议组织方，在首轮纯文本邮件中请求目标人物就“以色列—哈马斯战争”相关文章提供专业观点与评审意见，或商讨采访提纲与会议文档细节。

#### 阶段 2：诱导进入与载荷/钓鱼链接投递（共享文档或采访提纲诱饵）

* **行为序列与强迫交互**：
  1. 一旦目标回复同意审阅文稿、参与采访或查看会议文档，攻击者立即在后续邮件中附带精心伪装的恶意链接，诱导目标点击打开。
  2. 在面向邮箱凭据与 MFA 的钓鱼分支中，攻击者以“共享采访提纲或会议文档”为由将目标引流至高仿邮箱登录页面与二次验证界面；在 Microsoft 观测到的恶意载荷投递分支中，邮件将目标导向 `cloud-document-edit[.]onrender[.]com` 等站点，站点托管了一个伪装成待审阅草稿文档的 `.rar` 压缩包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在后续跟进邮件中向已同意配合的目标发送“待审阅文章草稿”或“共享采访提纲/会议文档”下载链接（如指向 `cloud-document-edit[.]onrender[.]com` 的压缩包链接）。

![阶段 2 实景（报告原图）：Microsoft 披露的 Mint Sandstorm（APT35）钓鱼邮件链接、.rar 压缩包、.pdf.lnk 双扩展名触发外联下载及持久化入侵链流程图](../../assets/report_screenshots/p2_cred/www-microsoft-com-69a3810cff_5910374d.png)

#### 阶段 3：端内凭据窃取或双扩展名载荷触发

* **行为序列与强迫交互**：
  1. **凭据与 MFA 窃取分支（Certfa Lab 披露路线）**：受害者在点击文档/提纲链接后进入高仿主流网页邮箱的登录框及短信两步验证（MFA）交互页面，被诱导实时输入邮箱账号、密码及短信验证码。
  2. **恶意载荷执行分支（Microsoft 披露路线）**：受害者下载并解压 `.rar` 压缩包后，内部释放出与文档同名的双扩展名快捷方式文件（`.pdf.lnk`）；一旦双击运行 `.pdf.lnk`，后台立即调用 `curl` 命令从攻击者控制的 `glitch[.]me` 与 `supabase[.]co` 子域名拉取多个 `.vbs` 脚本及重命名的合法命令行工具 `NirCmd`（用于静默无界面执行系统操作）。
* **真实诱骗原话 / 界面文案**：原文未披露高仿登录页面与 `.pdf.lnk` 诱饵文件名的逐字文本。

#### 阶段 4：账号实时接管、后门持久化与情报外传

* **行为序列与强迫交互**：
  1. 在凭据钓鱼分支中，攻击者利用实时捕获的密码与 MFA 验证码立即接管目标邮箱及云端资料，并反过来利用这些已失陷的真实合法邮箱向更多高价值目标发送下一轮钓鱼邮件。
  2. 在终端入侵分支中，恶意脚本 `Persistence.vbs` 将 `a.vbs` 写入注册表 `CurrentVersionRun` 启动项，或创建计划任务定期访问 `supabase[.]co` 下载 `.txt` 指令文件实现持久化。
  3. 攻击者通过 PowerShell 收集主机信息并写入 `documentLoger.txt` 等文本文件准备外传，并投放定制后门：包括 PowerShell 后门 `MischiefTut`（执行侦察命令、输出文本并下载补充工具）以及伪装为 Windows Media Player 的定制 DLL 后门 `MediaPl.dll`（落盘于 `C:\Users\[REDACTED]\AppData\Local\Microsoft\Media Player\MediaPl.dll`，运行传入图片路径时一方面在 Windows 照片应用中打开图片作掩护，另一方面从图片中解析 C2 配置并通过 AES-CBC 加密与 Base64 编码回传、调用 `_popen` 执行远程命令）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **定制后门 `MediaPl.dll`（`SHA-256: f2dec56acef275a0e987844e98afcc44bf8b83b4661e83f89c6a2a72c5811d5f`）核心机制**：
  * **落盘路径伪装**：释放至 `C:\Users\[REDACTED]\AppData\Local\Microsoft\Media Player\MediaPl.dll`，借 Windows Media Player 目录与名称掩护。
  * **图片隐写/载入掩护与 C2 通信**：以图片路径作为参数执行时，触发 Windows Photo 打开该图片以消除用户疑虑，同时从图片中解析 C2 信息；C2 通信采用 AES-CBC 加密并做 Base64 编码，通过 `_popen` 函数执行 C2 下发命令，并支持自终止及暂停/重试连接。
* **Microsoft Defender XDR 关键狩猎查询特征（还原攻击命令行与注册表痕迹）**：
  * **`.pdf.lnk` 双扩展名与 `curl` 载荷拉取命令特征**：
    ```kql
    DeviceProcessEvents
    | where InitiatingProcessCommandLine has_all('id=', '&Prog')
      and InitiatingProcessCommandLine has_any('vbs', '--ssl')
    ```
    ```kql
    DeviceFileEvents
    | where FileName endswith ".pdf.lnk"
    ```
  * **PowerShell 日志外传文件生成特征（`documentLoger.txt`）**：
    ```kql
    DeviceProcessEvents
    | where InitiatingProcessCommandLine has_all('powershell', '$pnt', 'Get-Content', 'gcm')
      and InitiatingProcessCommandLine has_any('documentLog', 'documentLoger', 'Logdocument')
    ```
  * **`Persistence.vbs` 写入注册表 Run 键持久化特征**：
    ```kql
    DeviceRegistryEvents
    | where ActionType == "RegistryValueSet" or ActionType == "RegistryKeyCreated"
    | where RegistryKey endswith @"SoftwareMicrosoftWindowsCurrentVersionRun"
       or RegistryKey endswith @"SoftwareMicrosoftWindowsCurrentVersionRunOnce"
       or RegistryKey endswith @"SoftwareMicrosoftWindowsCurrentVersionPoliciesExplorerRun"
    | where RegistryValueData has_any ("vbscript",".vbs")
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Certfa Lab: Fake Interview: The New Activity of Charming Kitten](https://blog.certfa.com/posts/fake-interview-the-new-activity-of-charming-kitten)
  * [Microsoft Security Blog: New TTPs observed in Mint Sandstorm campaign](https://www.microsoft.com/en-us/security/blog/2024/01/17/new-ttps-observed-in-mint-sandstorm-campaign-targeting-high-profile-individuals-at-universities-and-research-orgs)
