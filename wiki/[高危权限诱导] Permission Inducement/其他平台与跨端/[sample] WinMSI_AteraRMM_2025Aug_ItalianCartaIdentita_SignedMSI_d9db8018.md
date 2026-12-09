# [sample] 伪装意大利电子身份证诱饵投递武器化 AteraAgent MSI 样本分析（d9db8018）

* **攻击类型**：商业远控工具（RMM）滥用 / 高危权限诱导（被入侵站点政务证件办理诱饵 + 预配置黑产租户 ID 的正版 AteraAgent MSI 静默安装）
* **活跃时间与地区**：2025-08-22（样本首次捕获，与前日变体 `484c7e96` 共用同一租户 ID）· 意大利（假借意大利电子身份证 `cartaidentita` 办理诱骗下载）· 具体发案数、感染量与涉案金额原文未披露
* **涉事软件与样本**：滥用商业远控软件 `AteraAgent`（`Atera` RMM，恶意归类 `Atera-RMM-Abuse`）；原始交付文件名 `setup.msi`（OLE/MSI 复合文档，体积 `3,035,136` 字节）；被入侵投毒站点 `www[.]carrozzeriatrieste[.]net`；硬编码黑产集成商与租户凭据 `INTEGRATORLOGIN = info0pensieri.eu`、`ACCOUNTID = 001Q30000015af2IAA`；实样 SHA-256 `d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7`（关联加密归档 ZIP SHA-256 `2227df696561008330d51713007e42cd6d4f7e62c693db593cacac4cdf85fc43`）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/Atera-RMM-Abuse_d9db8018bb65_d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Atera-RMM-Abuse_d9db8018bb65710e.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：政务证件办理诱饵与被入侵站点引流

* **行为序列与强迫交互**：
  1. 攻击者利用被入侵的意大利本地网站 `www[.]carrozzeriatrieste[.]net` 搭建投毒下载页，假借意大利电子身份证（`cartaidentita`）办理或在线核验协助名义，引导目标用户下载名为 `setup.msi` 的 Windows 安装包（或结合带外技术协助话术要求用户启动远程协助/安装工具）。

![阶段 1 实景（同序列带外远程协助引导机制参照）：Windows Quick Assist「Get help」窗口，展示以远程协助为名引导受害者输入安全代码并交出屏幕查看与设备控制权（Let someone you trust view your screen or take control of your PC）的典型带外交互入口](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 政务证件办理与投毒命名诱饵】**
> * 借助被入侵站点 `www[.]carrozzeriatrieste[.]net` 假借意大利电子身份证（`cartaidentita`）办理场景诱骗受害者下载运行 `setup.msi`。（原文未披露网页具体逐字话术）

#### 阶段 2：诱导执行 MSI 安装包与 UAC 管理员权限放行

* **行为序列与强迫交互**：
  1. 受害者在 Windows 终端双击运行下载所得的 `setup.msi`。
  2. 系统弹出 User Account Control (UAC) 授权确认框，询问是否允许该应用对设备进行更改；由于安装器本身为正版商业 RMM 软件载体并伴随商业签名信任属性（不触发未知发布者高危黄牌警示），受害者极易轻信并点击「Yes」放行管理员级安装与服务驻留。

![阶段 2 实景（同序列 Windows 11 合法厂商签名 UAC 确认弹窗参照）：安全桌面弹出蓝白标题栏 User Account Control 窗口，询问「Do you want to allow this app to make changes to your device?」，显示 Verified publisher 已验证发布者信息及 Yes / No 按钮](../../assets/samples/windows/ref_official_win11_uac_signed_consent.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内额外自定义弹窗话术。

#### 阶段 3：静默部署 AteraAgent 服务并硬编码绑定攻击者租户

* **行为序列与强迫交互**：
  1. 放行安装后，`msiexec.exe` 调用 MSI 数据库内置的托管自定义动作封装（`SfxCA.dll` 与 `zzzzInvokeManagedCustomActionOutOfProcW`），在进程外静默执行安装指令。
  2. 安装过程读取安装包属性表中硬编码的集成商账号与黑产租户 ID（`INTEGRATORLOGIN = info0pensieri.eu`、`ACCOUNTID = 001Q30000015af2IAA`），将 `AteraAgent.exe` 及其配置文件 `AteraAgent.exe.config` 静默部署为系统持久化运维服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：终端接入攻击者 SaaS 控制台与持久化远程接管

* **行为序列与强迫交互**：
  1. 部署完成的 `AteraAgent.exe` 主动连接 Atera 官方云端 SaaS 运维后端，并使用预置租户凭据将受害主机注册上线至攻击者控制的运维面板。
  2. 攻击者无需投放任何传统自定义木马二进制，即可通过商业 RMM 控制台获得受害主机的完整屏幕查看与交互式鼠标键盘接管、后台文件传输及管理员权限命令行执行能力。

![阶段 4 实景（同序列商业 RMM 远程运维控制台机制参照，非 Atera 专属面板）：以 SimpleHelp 6.0 技师控制台展示商业 RMM 上线后的设备树列表、实时屏幕预览（Status: In Use）、文件传输与系统状态监控界面](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地 MSI 容器与结构实证**：
  * 本地落盘文件 SHA-256 为 `d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7`，体积 `3,035,136` 字节，文件头魔数 `d0cf11e0a1b11ae1` 确认为标准 OLE/MSI 复合文档。
  * 安装包内含 `AteraAgent.exe`、`AteraAgent.exe.config` 及数据库描述文本 `"This installer database contains the logic and data required to install AteraAgent."`。
  * 静态特征命中 `atera`、`rundll32`、`customaction`、`wix`、`DigiCert`（55+ 处证书链字符串引用）以及托管自定义动作封装 `SfxCA.dll` 和 `zzzzInvokeManagedCustomActionOutOfProcW`。
* **实测提取的安装命令行模板与硬编码黑产租户 ID**：
  * 从二进制静态字节流直接提取的静默安装参数传递模板与硬编码黑产集成商/租户字段如下：
```text
/i /IntegratorLogin="[INTEGRATORLOGIN]" /CompanyId="[COMPANYID]" /IntegratorLoginUI="[INTEGRATORLOGINUI]" /CompanyIdUI="[COMPANYIDUI]" /FolderId="[FOLDERID]" /AccountId="[ACCOUNTID]"
...
INTEGRATORLOGIN: info0pensieri.eu
ACCOUNTID:       001Q30000015af2IAA
```
  * 该硬编码租户 ID `001Q30000015af2IAA` 与前日捕获的同源样本 `484c7e96` 完全一致，表明攻击者在跨日投毒活动中持续复用同一 SaaS 账号资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为 MalwareBazaar 实时捕获样本的本地深度逆向档案，未另附独立外部网页报告链接（关联上下文为 Luna Moth 等团伙滥用 Atera RMM 远控的同类事件链）。
* **真实下载样本**：
  * 家族/来源：`Atera-RMM-Abuse`（MalwareBazaar 实时捕获）
  * 实测 SHA-256：`d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7`（归档 ZIP SHA-256：`2227df696561008330d51713007e42cd6d4f7e62c693db593cacac4cdf85fc43`）
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/Atera-RMM-Abuse_d9db8018bb65_d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Atera-RMM-Abuse_d9db8018bb65710e.msi`
