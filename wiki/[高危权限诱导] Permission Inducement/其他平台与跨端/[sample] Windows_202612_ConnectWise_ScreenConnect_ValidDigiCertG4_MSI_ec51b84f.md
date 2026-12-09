# [sample] Windows ConnectWise ScreenConnect（ec51b84f）合法 DigiCert G4 签名商业 RMM 武器化 MSI 样本剖析

* **攻击类型**：高危权限诱导 · 合法签名商业 RMM 远控安装器滥用（`ConnectWise ScreenConnect`）
* **活跃时间与地区**：首次捕获日期 `2026-12-03`（来源：MalwareBazaar 在野样本）· 具体受害地区与感染数量未在单包档案中披露
* **涉事软件与样本**：伪装/滥用商业远程控制软件 `ConnectWise ScreenConnect` MSI 安装包（`ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.msi`，`10,260,480` 字节）；数字签名方 `ConnectWise, LLC`（证书链 `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1`，关联校验地址 `hxxp://ocsp[.]digicert[.]com`、`hxxp://crl3[.]digicert[.]com/DigiCertTrustedRootG4[.]crl`）；关联恶意家族 `ConnectWise-ScreenConnect-Abuse`（情报标签：`ConnectWise, msi, rmm-abuse, ScreenConnect, signed`）；原档标注远控实例与中继信息 `ScreenConnect Client (b8d078cf2308a90e)` / `?e=Access&h=instance-izabov-relay[.]screenconnect[.]com`；SHA-256 `ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/ConnectWise-ScreenConnect-Abuse_ec51b84f7c42_ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/ConnectWise-ScreenConnect-Abuse_ec51b84f7c426e36.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：带外 IT 支持或业务核验诱导下载 MSI

* **行为序列与强迫交互**：
  1. 攻击者冒充企业 IT 服务台支持人员、财务/税务核验专员或客服代表，通过邮件或语音/即时通信引导目标用户下载正版 `ConnectWise ScreenConnect` 客户端 MSI 安装包。
  2. 由于安装包直接采用官方签发组件而非未签名恶意木马，常规邮件附件拦截与浏览器下载信誉拦截难以将其识别为高危可执行体。
* **真实诱骗原话 / 界面文案**：原文未披露本单包样本具体投递邮件或语音对话原话（安装包本身为原生 MSI 容器，未内置中文/英文社会工程学诱骗页面）。

![阶段 1 实景（机制参照）：Windows 远程协助与带外支持诱导场景参考（图中展示 Windows Quick Assist 窗口“Get help”，提示“Let someone you trust view your screen or take control of your PC.”，用于参照以 IT 运维支持或业务核查为借口引导受害者在 Windows 端启动远程协助或下载商业 RMM 安装包的行为入口）](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

#### 阶段 2：借助合法厂商签名绕过系统警示并诱导 UAC 放行

* **行为序列与强迫交互**：
  1. 受害者双击运行 10.26 MB 的 MSI 安装包后，Windows 系统校验其嵌入式数字签名——来自 `ConnectWise, LLC` 并由 `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` 合法签发，签名链完全有效。
  2. 由于携带受信任的合法厂商签名，Windows SmartScreen 与用户账户控制（UAC）不会弹出“未知发布者”黄色警示框，而是显示已验证发布者状态的常规权限确认界面，诱导受害者放松警惕并点击「Yes」授予管理员安装权限。
* **真实诱骗原话 / 界面文案**：MSI 内部未携带定制化欺骗文本；合法签名程序触发的系统原生 UAC 确认框形态如下参照图所示。

![阶段 2 实景（机制参照）：Windows 11 合法厂商签名 UAC 授权确认弹窗（图中展示已验证发布者签名的 User Account Control 弹窗，询问“Do you want to allow this app to make changes to your device?”并显示 Verified publisher 与 Yes / No 按钮，用于参照正版签名商业 RMM 安装器绕过未知发布者黄牌警示后的提权确认界面）](../../assets/samples/windows/ref_official_win11_uac_signed_consent.png)

#### 阶段 3：静默注册后台服务并回连攻击者云端中继

* **行为序列与强迫交互**：
  1. 用户点击放行后，Windows Installer（`msiexec.exe`）解压内嵌安装资源并注册 `ScreenConnect Client` 系统后台服务。
  2. 按原情报归档记录，该类武器化配置通过 `?e=Access` 参数启用无人值守持久访问模式（而非单次受控协助），使客户端自动回连至攻击者租用的云端中继实例（原档记录为 `instance-izabov-relay[.]screenconnect[.]com`，实例 ID `b8d078cf2308a90e`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：云端远控台持久接管终端

* **行为序列与强迫交互**：
  1. 目标主机在攻击者的 ScreenConnect 云端租户控制台上线后，攻击者无需自建传统恶意 C2 基础设施，即可借助正版远控通道获得完整桌面屏幕查看与交互控制、文件传输及系统级命令执行权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：商业 RMM 远程运维接管控制台机制参照（图中为 SimpleHelp 技师端控制台实景，左侧展示设备分组与在线状态，中部展示远程桌面缩略图、主机信息与操作工具栏，用于参照受害者放行预配置商业 RMM 安装包后攻击者端实现的完整终端接管形态，非 ConnectWise ScreenConnect 专属面板）](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **容器格式与文件特征**：
  * 样本 `ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.msi` 为 `10,260,480` 字节的标准 OLE2 复合文档（文件头魔数 `d0cf11e0...`）。
* **合法代码签名链与信任逃逸**：
  * 二进制完整嵌入 `ConnectWise, LLC` 数字签名及 `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` 证书链，直接包含 DigiCert 吊销状态校验端点字符串：
    * `hxxp://ocsp[.]digicert[.]com`
    * `hxxp://crl3[.]digicert[.]com/DigiCertTrustedRootG4[.]crl`
  * 在纯静态二进制与证书校验维度，安装包本体与企业正常 IT 部署的官方 ScreenConnect 客户端一致，不具有典型破解或自签名特征。
* **静态可读边界核验**：
  * 对落盘 MSI 原始字节的直接字符串扫描显示，文件整体为不透明二进制/OLE 容器封装（`printable_ratio=0.0`），原始明文扫描仅直接提取到 DigiCert OCSP/CRL 证书校验地址，未在未解包原生字节表层直接看到明文攻击者中继域名或网页钓鱼表单文本；其恶意归因高度依赖投递语境与安装包运行后的外连行为特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9`）：[bazaar.abuse.ch/sample/ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9/](https://bazaar.abuse.ch/sample/ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9/)
  * 样本总库归档（原始加密归档）：[ConnectWise-ScreenConnect-Abuse_ec51b84f7c42_ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/ConnectWise-ScreenConnect-Abuse_ec51b84f7c42_ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.zip)
  * 样本总库归档（解包载荷）：[ConnectWise-ScreenConnect-Abuse_ec51b84f7c426e36.msi](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/ConnectWise-ScreenConnect-Abuse_ec51b84f7c426e36.msi)
  * 调研语料本地路径：[ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.msi](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ec51b84f7c426e36/ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.msi)
