# [sample] Windows 2025-06 AteraAgent 巴西地区法院主题商业 RMM 安装包 Tribunal-Regional---681.msi（司法传票恐吓实样）

* **攻击类型**：高危权限诱导 · 商业远程监控与管理（RMM）工具滥用（冒充巴西地区法院诉讼传票诱骗安装）
* **活跃时间与地区**：2025-06-18 首次捕获（MalwareBazaar 在野样本池） · 瞄准巴西企事业单位及办公终端（发案数、感染量与涉案金额未在单包样本档案中披露）
* **涉事软件与样本**：伪装主题「巴西地区法院第 681 号案卷（`Tribunal-Regional---681`）」；滥用商业 RMM 软件 `AteraAgent`（开发商 `Atera networks`）；原始样本名 `Tribunal-Regional---681.msi`（`2,994,176` 字节，OLE2/MSI 格式，魔数 `0xd0cf11e0`）；情报标签 `Atera, AteraAgent, gtribweb-com-br, msi, signed`；涉及组件描述包含 `AteraAgent.exe`、`AteraAgent.exe.config`、`BouncyCastle.Crypto.dll`、`Newtonsoft.Json.dll`、`PubNub.dll`；SHA-256 `5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AteraAgent-BrazilCourt-MSI_5b815c2db7a4_5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AteraAgent-BrazilCourt-MSI_5b815c2db7a44165.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充巴西地区法院发送诉讼通知引流

* **行为序列与强迫交互**：
  1. 攻击者以「巴西地区法院第 681 号案卷（`Tribunal-Regional---681.msi`）」等司法传票或诉讼文书为诱饵，向巴西企事业单位人员发送钓鱼通知或诱导链接（关联情报标签 `gtribweb-com-br`）。
  2. 利用司法诉讼与官方文书核查造成的心理恐慌，诱导受害者下载并打开名为法院案卷的 `.msi` 安装包。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件或钓鱼落地页的具体逐字话术；投递样本名采用葡萄牙语司法机构名称 `Tribunal-Regional---681.msi` 制造权威与紧迫感。

![阶段 1 实景（机制参照）：Windows 端带外公文核验与远程协助引导场景参照（画面为 Windows Quick Assist 窗口「Get help」，说明 "Let someone you trust view your screen or take control of your PC."，包含「Security code from assistant」输入框与「Submit」按钮，用于参照商业远控/协助诱导流程中的前置沟通环节）](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

#### 阶段 2：借商业 RMM 厂商外观绕过防护并诱导 UAC 放行

* **行为序列与强迫交互**：
  1. 受害者双击运行 `Tribunal-Regional---681.msi` 后，因其本质为商业 `AteraAgent` 安装包（情报标记含 `signed`），可绕过传统基于恶意代码特征的查杀与部分应用白名单防护。
  2. 系统弹出 Windows 用户账户控制（UAC）授权确认窗口时，正版商业软件厂商身份外观进一步削弱受害者的警惕心理，诱导其点击「Yes」授予安装权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段定制化窗口提示文案。

![阶段 2 实景（机制参照）：Windows 11 用户账户控制（UAC）已验证发布者授权弹窗参照（画面显示系统询问 "Do you want to allow this app to make changes to your device?"，呈现 "Verified publisher" 标识及 Yes / No 按钮，对照合法厂商签名 MSI 诱导用户放行高危系统变更的交互界面）](../../assets/samples/windows/ref_official_win11_uac_signed_consent.png)

#### 阶段 3：静默部署远控代理与云通道信令注册

* **行为序列与强迫交互**：
  1. 安装放行后，包体在受害主机静默注册并启动 `AteraAgent` 系统级远控代理服务，文件命名所宣称的「法院案卷」与实际安装的 IT 远控代理形成完全语义背离。
  2. 根据情报与归档分析，包体依托 `PubNub.dll` 等云消息组件与攻击者预设的控制端租户建立实时信令与指令通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：攻击者实时接管受害终端

* **行为序列与强迫交互**：
  1. 受控主机在攻击者 Atera 控制面板上线后，攻击者可实时执行屏幕接管、文件窃取及系统命令下发，对受害企事业单位开展后续勒索或数据窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：商业 RMM 远程运维接管控制台机制参照（画面为 SimpleHelp 6.0 技师端控制台，非 AteraAgent 专属面板；左侧展示设备树与在线状态，中部显示目标主机 `Windows 11` 会话详情与实时桌面画面，底部展示 CPU 55% 与内存 89% 状态条，参照远控代理部署后攻击者的后台控制视角）](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与载体属性**：
  * 载体类型为 Windows Installer（OLE2/MSI），文件头魔数 `0xd0cf11e0`，文件总大小 `2,994,176` 字节。
  * 本地磁盘静态解析显示其为标准不透明 OLE 容器结构，共提取 `1,249` 条二进制内部串，静态层未见明文 C2 URL 或传统恶意代码载荷。
* **对抗与检测特征边界**：
  * **语义背离对抗**：外部文件名 `Tribunal-Regional---681.msi` 伪装司法传票文档，内部实质为 `AteraAgent` 商业 RMM 安装包（归档情报记录关联 `Atera networks`、`AteraAgent.exe`、`AteraAgent.exe.config`、`BouncyCastle.Crypto.dll`、`Newtonsoft.Json.dll` 及 `PubNub.dll`）。
  * **静态边界说明**：本地二进制字符串扫描未直接回显 `PubNub` 明文信令串或独立外联 URL，样本的恶意性主要体现在「司法公文社工命名 + 商用 RMM 租户绑定」的投递上下文与安装行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 MalwareBazaar 捕获样本之本地静态逆向与归档分析；关联背景事件参见同目录档案 `[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（首次捕获日期：`2025-06-18`；情报标签：`Atera, AteraAgent, gtribweb-com-br, msi, signed`；SHA-256：`5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223`）
  * 样本总库归档路径：[AteraAgent-BrazilCourt-MSI_5b815c2db7a4.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AteraAgent-BrazilCourt-MSI_5b815c2db7a4_5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.zip)
  * 样本总库载荷路径：[AteraAgent-BrazilCourt-MSI_5b815c2db7a44165.msi](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AteraAgent-BrazilCourt-MSI_5b815c2db7a44165.msi)
  * 语料库解压路径：[5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5b815c2db7a44165/5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.msi)
