# [sample] Windows 2025-02 AteraAgent 合法商业 RMM 冒充巴西电子税务发票 NF_e.msi（2.99 MB 正版安装包拉美财税社工滥用实样）

* **攻击类型**：高危权限诱导 · 商业远程监控与管理（RMM）工具滥用（伪装巴西电子税务发票诱骗安装）
* **活跃时间与地区**：2025-02-05 捕获（MalwareBazaar 在野样本池） · 瞄准巴西及拉美地区企业财务人员（发案数、感染量与涉案金额未在单包样本档案中披露）
* **涉事软件与样本**：伪装主题「巴西电子税务发票（`NF_e` / Nota Fiscal Eletrônica）」；滥用正版商业 RMM 软件 `AteraAgent`（开发商 `Atera networks`）；原始样本名 `NF_e.msi`（`2,994,176` 字节，OLE2/MSI 格式，魔数 `d0cf11e0a1b11ae1`）；关联 DLL 组件 `AteraAgent.exe`、`AteraAgent.exe.config`、`BouncyCastle.Crypto.dll`、`ICSharpCode.SharpZipLib.dll`、`Newtonsoft.Json.dll`、`PubNub.dll`、`SFXCA.dll`；SHA-256 `60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AteraAgent-NFe-RMM-MSI_60a7462362c1_60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AteraAgent-NFe-RMM-MSI_60a7462362c1.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：巴西电子税务发票主题接触与投递引流

* **行为序列与强迫交互**：
  1. 攻击者将预设云端租户配置的正版商业运维软件 `AteraAgent` 安装包重命名为 `NF_e.msi`，精准仿冒巴西企业财务日常处理的官方电子税务发票（Nota Fiscal Eletrônica）简称 `NF_e`。
  2. 攻击者通过财税邮件或带外技术协助话术向目标巴西企业财务人员投递该 `.msi` 文件，利用「发票核验 / 财税单据处理」业务紧迫感诱导受害者在 Windows 终端下载并双击运行。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件或带外沟通的具体逐字话术；样本投递文件名使用巴西电子税务发票简称 `NF_e.msi` 作为社工诱饵。

![阶段 1 实景（机制参照）：Windows 端带外远程协助与税务/公文核验引导场景参照（画面为 Windows Quick Assist 窗口「Get help」，说明 "Let someone you trust view your screen or take control of your PC."，包含「Security code from assistant」输入框与「Submit」按钮，用于参照此类商业远控/协助诱导的前置社工交互环节）](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

#### 阶段 2：依托合法商业软件元数据绕过拦截并触发 UAC 授权放行

* **行为序列与强迫交互**：
  1. 受害者双击运行 `NF_e.msi` 后，由于安装包内含完整的 `Atera networks` 官方 `AteraAgent` 组件与安装数据库逻辑，无传统恶意二进制特征，从而规避常规邮件网关与终端静态查杀。
  2. 安装程序按标准 Windows Installer 流程拉起系统用户账户控制（UAC）授权弹窗，借助商业 RMM 厂商合法身份外观降低受害者警觉，诱导其点击「Yes」放行系统级安装权限。
* **真实诱骗原话 / 界面文案**：
  * 样本内部 MSI 数据库标准安装描述文本：`"This installer database contains the logic and data required to install AteraAgent."`（直译：“此安装程序数据库包含安装 AteraAgent 所需的逻辑与数据。”）

![阶段 2 实景（机制参照）：Windows 11 用户账户控制（UAC）已验证发布者授权弹窗参照（画面显示系统提示 "Do you want to allow this app to make changes to your device?" 并展示 "Verified publisher" 合法发布者标识及 Yes / No 按钮，说明商业 RMM 安装包借合法厂商外观诱导用户放行高危安装权限的交互机制）](../../assets/samples/windows/ref_official_win11_uac_signed_consent.png)

#### 阶段 3：静默部署 AteraAgent 服务并绑定攻击者云租户

* **行为序列与强迫交互**：
  1. 受害者确认安装后，MSI 安装包在主机后台静默部署 `AteraAgent.exe` 及其依赖运行库（包括 `PubNub.dll`、`BouncyCastle.Crypto.dll`、`Newtonsoft.Json.dll` 等）。
  2. 代理服务以高权限驻留系统，并依据预配置参数将受控财务主机自动纳管至攻击者控制的 Atera 云端租户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：建立 SYSTEM 级远程桌面与文件控制通道

* **行为序列与强迫交互**：
  1. 终端在攻击者远控管理端上线后，攻击者无需再次请求受害者确认即可获得持续的远程桌面接管、文件传输及远程命令行执行能力。
  2. 后续攻击者可直接在财务主机上窃取凭证、篡改账务或横向渗透企业内网。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：商业 RMM 远程运维接管控制台机制参照（画面为 SimpleHelp 6.0 技师端控制台，非 AteraAgent 专属面板；左侧展示设备分组与在线主机列表，中部显示目标主机 `Windows 11` 会话状态与实时桌面缩略图，底部展示 CPU 55% 与内存 89% 状态监控，用以参照 RMM 代理部署后攻击者获得的远控接管视角）](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与载体属性**：
  * 文件格式为 Windows Installer 复合文档（OLE2/MSI），文件头魔数 `d0cf11e0a1b11ae1`，总大小 `2,994,176` 字节。
  * 本地磁盘静态检测未发现独立恶意载荷或常规恶意 URL 硬编码，攻击对抗完全建立在「业务文件名伪装（`NF_e.msi`）+ 合法商业 RMM 二进制复用」的语义错配之上。
* **内嵌组件与静态字符串锚点**：
  * 包含官方组件标识与运行库：`AteraAgent[.]exe`、`AteraAgent[.]exe[.]config`、`Atera networks`、`BouncyCastle[.]Crypto[.]dll`、`ICSharpCode[.]SharpZipLib[.]dll`、`Newtonsoft[.]Json[.]dll`、`PubNub[.]dll`、`SFXCA[.]dll`（.NET 自定义动作宿主）。
  * 标准 MSI 宿主与系统库引用：`msi[.]dll`、`Cabinet[.]dll`、`OLEAUT32[.]dll`、`SHLWAPI[.]dll`，以及安装器描述串 `This installer database contains the logic and data required to install AteraAgent[.]`。
  * 静态边界说明：本地磁盘落盘样本为哈希命名且基础证书表提取为空，原始提交文件名 `NF_e.msi` 与远程租户交互细节源自 MalwareBazaar 情报归档上下文。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 MalwareBazaar 捕获样本之本地静态逆向与归档分析；关联背景事件参见同目录档案 `[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（捕获日期：`2025-02-05`；原始归档与样本 SHA-256：`60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b`）
  * 样本总库归档路径：[AteraAgent-NFe-RMM-MSI_60a7462362c1.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AteraAgent-NFe-RMM-MSI_60a7462362c1_60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.zip)
  * 样本总库载荷路径：[AteraAgent-NFe-RMM-MSI_60a7462362c1.msi](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AteraAgent-NFe-RMM-MSI_60a7462362c1.msi)
  * 语料库解压路径：[60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/60a7462362c166a1/60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.msi)
