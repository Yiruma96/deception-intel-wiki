# [sample] Windows 2025-08 AteraAgent 官方 WiX 安装包 setup.msi（硬编码攻击者租户邮箱 INTEGRATORLOGIN 实样）

* **攻击类型**：高危权限诱导 · 商业远程监控与管理（RMM）工具滥用（官方 WiX 安装包硬编码攻击者云租户绑定）
* **活跃时间与地区**：2025-08-21 首次捕获（MalwareBazaar 在野样本池） · 涉及欧洲外部租户邮箱 `info@pensieri[.]eu`（发案数、实际受害地区分布与涉案金额未在单包样本档案中披露）
* **涉事软件与样本**：伪装主题「IT 运维技术支持 / 通用安装程序 `setup.msi`」；滥用官方正版 `Atera networks` 商业 RMM 代理 `AteraAgent`（含 `AteraAgent.exe`、`AteraAgent.exe.config`）；原始样本名 `setup.msi`（`3,035,136` 字节，OLE2/MSI 格式）；情报标签 `001Q30000015af2IAA, Atera, AteraAgent, msi, signed`；硬编码攻击者租户绑定邮箱 `INTEGRATORLOGIN = info@pensieri[.]eu`；官方构建符号与工具链路径 `C:\agent\_work\36\s\wix\...\SfxCA.pdb`、`hxxps://wixtoolset[.]org/`；SHA-256 `484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AteraAgent-RMM-Abuse_484c7e962e62_484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AteraAgent-RMM-Abuse_484c7e962e6245d8.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼邮件与假技术支持接触引流

* **行为序列与强迫交互**：
  1. 攻击者通过 Atera 官方平台生成绑定其自身租户账号的 `AteraAgent` WiX MSI 安装包（原始样本名 `setup.msi`）。
  2. 攻击者借钓鱼邮件或假冒 IT 技术支持协助名义，向目标用户发送并诱导其下载运行 `setup.msi`。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件或假技术支持沟通的具体逐字话术。

![阶段 1 实景（机制参照）：Windows 端带外 IT 运维/远程技术协助引导场景参照（画面为 Windows Quick Assist 窗口「Get help」，说明 "Let someone you trust view your screen or take control of your PC."，包含「Security code from assistant」输入框与「Submit」按钮，用于参照假 IT 支持引导安装远控的交互阶段）](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

#### 阶段 2：借官方 WiX 安装包与签名白名单诱导 UAC 放行

* **行为序列与强迫交互**：
  1. 受害者运行 `setup.msi` 后，因安装包系 `Atera networks` 官方 WiX 构建产物（情报标记含 `signed`），无传统恶意二进制特征，从而绕过传统邮件网关与终端杀软拦截。
  2. 当系统弹出 Windows 用户账户控制（UAC）授权弹窗时，合法商业软件身份外观诱导受害者点击「Yes」放行管理员级安装操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段定制化界面弹窗文案。

![阶段 2 实景（机制参照）：Windows 11 用户账户控制（UAC）已验证发布者授权弹窗参照（画面显示系统提示 "Do you want to allow this app to make changes to your device?"，呈现 "Verified publisher" 标识及 Yes / No 按钮，对照合法厂商签名商业 RMM 安装包诱导用户放行高危权限的交互节点）](../../assets/samples/windows/ref_official_win11_uac_signed_consent.png)

#### 阶段 3：静默绑定攻击者租户邮箱并部署远控代理

* **行为序列与强迫交互**：
  1. 安装程序在用户放行后自动将 `AteraAgent.exe` 及配置文件部署至受害终端并注册为系统服务。
  2. 安装包依据属性表中预置的第三方租户账号 `INTEGRATORLOGIN = info@pensieri[.]eu`（结合 `COMPANYID` 属性），在无需额外交互的情况下将受害终端自动纳管至攻击者的 Atera 云控制台。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免交互远程命令下发与桌面接管

* **行为序列与强迫交互**：
  1. 终端成功绑定至 `info@pensieri[.]eu` 控制面板后，攻击者获得最高系统权限的远程命令行与桌面接管能力。
  2. 攻击者可在后台免交互下发后续窃密、横向移动或勒索载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：商业 RMM 远程运维接管控制台机制参照（画面为 SimpleHelp 6.0 技师端控制台，非 AteraAgent 专属面板；左侧列出设备分组与在线终端，中部显示 `Windows 11` 目标会话详情与实时屏幕预览，底部显示 CPU 55% 与内存 89% 状态监控，用以参照 RMM 纳管后攻击者的远控接管能力）](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与官方 WiX 工具链指纹**：
  * 载体为标准 OLE2/MSI 复合文档，文件大小 `3,035,136` 字节；本地静态扫描共提取 `1,311` 条二进制内部串，无明文传统恶意脚本或显式外联 C2 域名。
  * 包含官方构建符号路径 `C:\agent\_work\36\s\wix\...\SfxCA.pdb` 与工具链链接 `hxxps://wixtoolset[.]org/`，表明其为 Atera 官方流水线打包的正版 WiX 安装器。
* **关键租户绑定取证锚点**：
  * 原样本分析提取到硬编码的第三方租户属性串 `info@pensieri[.]euINTEGRATORLOGINCOMPANYID`（即 `INTEGRATORLOGIN = info@pensieri[.]eu`），以及 `AteraAgent.exe`、`AteraAgent.exe.config`、`Atera networks` 等标识。
  * 静态边界说明：由于常规 MSI 表数据可能存在压缩或编码存储，本地基础字符串提取未直接命中明文 `INTEGRATORLOGIN` 串，完整属性核验需结合 MSI 数据库表解析或企业域名白名单审计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 MalwareBazaar 捕获样本之本地静态逆向与归档分析；关联背景事件参见同目录档案 `[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（首次捕获日期：`2025-08-21`；情报标签：`001Q30000015af2IAA, Atera, AteraAgent, msi, signed`；SHA-256：`484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526`）
  * 样本总库归档路径：[AteraAgent-RMM-Abuse_484c7e962e62.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AteraAgent-RMM-Abuse_484c7e962e62_484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.zip)
  * 样本总库载荷路径：[AteraAgent-RMM-Abuse_484c7e962e6245d8.msi](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AteraAgent-RMM-Abuse_484c7e962e6245d8.msi)
  * 语料库解压路径：[484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/484c7e962e6245d8/484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.msi)
