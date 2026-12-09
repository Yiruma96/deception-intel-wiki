# [sample] Windows 2025-08 ConnectWise 航旅主题法语假 Adobe Flash PDF（Accelya NDC SPRK 诱下 ScreenConnect 持久控制实样）

* **攻击类型**：高危权限诱导 · 伪装 PDF 插件更新诱骗下载商业远程监控与管理（RMM）工具
* **活跃时间与地区**：2025-08-04 首次捕获（MalwareBazaar 在野样本池） · 瞄准法语区及国际航空票务与旅行社行业机构（发案数、感染量与涉案金额未在单包样本档案中披露）
* **涉事软件与样本**：伪装主题「Accelya NDC SPRK 航旅分销业务单据 / FlightBridge 航空行程回执（`Air Travel Receipt`）」与假「Adobe Flash Player / Adobe 模块」；滥用商业 RMM 软件 `ConnectWise ScreenConnect`（`ScreenConnect.ClientSetup.msi`）；原始样本名 `Accelya NDC SPRK.pdf`（`208,656` 字节，PDF 格式）；情报标签 `51-89-204-89, ConnectWise, pdf, ScreenConnect`；恶意下载域名与 URI `hxxps://wakilamakila[.]com/Bin/ScreenConnect[.]ClientSetup[.]msi?e=Access&y=Guest&c=Administrator&c=&c=&c=&c=&c=&c=&c=`；SHA-256 `9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/ConnectWise-PDF-Lure_9ab20ec2ce6e_9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/ConnectWise-PDF-Lure_9ab20ec2ce6e78ca.pdf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：航旅业务单据投递引流

* **行为序列与强迫交互**：
  1. 攻击者面向使用 **Accelya NDC SPRK** 航旅分销系统的航空票务机构与旅行社，发送名为 `Accelya NDC SPRK.pdf` 的业务单据附件。
  2. 诱饵文件以 `FlightBridge` 航空行程与费用回执（`Air Travel Receipt`）为视觉背景，利用日常票务核对场景诱导业务人员打开查看。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文与发件人信息；投递附件名使用行业系统名称 `Accelya NDC SPRK.pdf`。

#### 阶段 2：模糊单据叠加假 Adobe 插件提示诱导点击下载

* **行为序列与强迫交互**：
  1. 受害者打开 `Accelya NDC SPRK.pdf` 后，页面呈现刻意模糊处理的 `FlightBridge` / `Air Travel Receipt` 单据页面，右上角标注 `VIEW ONLY`。
  2. 页面上方覆盖醒目的红色法语提示，声称必须安装 Adobe 模块方可查看文档内容，并在页面正中放置仿冒 Adobe Flash 的红色 `f` 图标与绿色 `DOWNLOAD` 按钮。
  3. 页面嵌有多处可点击的 PDF `/URI` 链接注解，受害者点击提示区域或下载按钮后，浏览器即被导向仿冒域名 `wakilamakila[.]com` 下载预配置了无人值守访问参数的 `ScreenConnect.ClientSetup.msi`。
* **真实诱骗原话 / 界面文案**：

> **【PDF 诱饵页面法语提示与按钮文案】**
> * `"Pour consulter le contenu de ce document, vous devez installer le module Adobe"`（直译：“要查看此文档的内容，您必须安装 Adobe 模块”）
> * 界面视觉标识：`"VIEW ONLY"`、`"FlightBridge"`、`"Air Travel Receipt"`、`"DOWNLOAD"`

![阶段 2 实景（本样本实提首页）：`Accelya NDC SPRK.pdf` 第 1 页实景（SHA-256 前缀 `9ab20ec2ce6e`）：模糊的 `FlightBridge` / `Air Travel Receipt` 航旅单据页面上覆盖红色法语提示 "Pour consulter le contenu de ce document, vous devez installer le module Adobe"，配有红色 Adobe Flash `f` 图标与绿色 `DOWNLOAD` 按钮](../../assets/samples/windows/9ab20ec2ce6e_pdf_lure_page1.png)

#### 阶段 3：诱导运行合法签名 RMM 安装包并放行系统 UAC 提权

* **行为序列与强迫交互**：
  1. 受害者将下载后的 `ScreenConnect.ClientSetup.msi` 误认为查看航旅 PDF 所需的 Adobe 组件并双击运行。
  2. 由于下载目标为商业软件 `ConnectWise ScreenConnect` 安装包，触发 Windows 用户账户控制（UAC）确认时呈现合法厂商外观，诱导用户点击「Yes」或输入管理员凭据放行安装与后台服务驻留。
  3. （注：本地归档样本仅为诱饵 PDF 本身，下游 `ScreenConnect.ClientSetup.msi` 载荷未随附于本地压缩包内，由 PDF `/URI` 链接路径及情报归档记录印证。）
* **真实诱骗原话 / 界面文案**：原文未披露下游安装包界面定制化文案。

![阶段 3 实景（机制参照）：Windows 11 用户账户控制（UAC）签名安装器提权确认参照（画面显示 `Adobe Acrobat Reader DC Installer` 提权窗口，包含 "Do you want to allow this app to make changes to your device?"、"Verified publisher: Adobe Inc." 与管理员凭据/Yes/No 确认项，参照假借 Adobe 插件升级诱导用户放行 MSI 安装权限的交互环节）](../../assets/samples/windows/ref_official_win11_uac_signed_adobe_cred.png)

#### 阶段 4：无人值守 ScreenConnect 代理上线与工作站接管

* **行为序列与强迫交互**：
  1. 下载链接中硬编码 `?e=Access&y=Guest&c=Administrator` 等无人值守参数，使安装完成的 ScreenConnect 客户端直接静默注册至攻击者控制端的 `Administrator` 持久化访问分组。
  2. 攻击者随即远程接管航旅及财务人员工作站，开展票务欺诈、凭证窃取或企业内网勒索渗透。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：商业 RMM 远程运维接管控制台机制参照（画面为 SimpleHelp 6.0 技师端控制台，非 ConnectWise ScreenConnect 专属面板；左侧显示设备列表与分组，中部显示目标 `Windows 11` 终端会话及实时桌面缩略图，底部显示 CPU 55% 与内存 89% 状态条，参照无人值守 RMM 代理部署后攻击者获得的远程控屏与命令行接管能力）](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **PDF 载体属性与反静态文本混淆**：
  * 文件大小为 `208,656` 字节，可打印字符比例较高（`printable_ratio = 0.617`，共 `362` 条可读字符串）。
  * 解压 Flate 文本流可见攻击者使用字符间距微调拆词排版对抗静态法语关键词扫描：
    ```text
    Pour consulter le )-2(co)4(ntenu de c)-4(e)3( docum ent...
    ```
* **Link 注解与无人值守 RMM 下载 URI**：
  * PDF 内部嵌入多处可点击 Link 注解（`Rectangle` / `/URI` 动作），均指向同一预配置 `ScreenConnect` 客户端安装器直链（已去活）：
    ```text
    /URI (hxxps://wakilamakila[.]com/Bin/ScreenConnect[.]ClientSetup[.]msi?e=Access&y=Guest&c=Administrator&c=&c=&c=&c=&c=&c=&c=)
    ```
  * 其中 `e=Access&y=Guest&c=Administrator` 参数将客户端直接配置为无人值守访问模式（Unattended Access）并归入 `Administrator` 组别，显著降低受害者感知风险。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 MalwareBazaar 捕获样本之本地静态逆向与归档分析；关联背景事件参见同目录档案 `[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（首次捕获日期：`2025-08-04`；情报标签：`51-89-204-89, ConnectWise, pdf, ScreenConnect`；SHA-256：`9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d`）
  * 样本总库归档路径：[ConnectWise-PDF-Lure_9ab20ec2ce6e.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/ConnectWise-PDF-Lure_9ab20ec2ce6e_9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.zip)
  * 样本总库载荷路径：[ConnectWise-PDF-Lure_9ab20ec2ce6e78ca.pdf](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/ConnectWise-PDF-Lure_9ab20ec2ce6e78ca.pdf)
  * 语料库解压路径：[9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.pdf](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9ab20ec2ce6e78ca/9ab20ec2ce6e78ca129ebfd4e0d1e844de1b03c7fbac9ea9a681d0dd6383029d.pdf)
