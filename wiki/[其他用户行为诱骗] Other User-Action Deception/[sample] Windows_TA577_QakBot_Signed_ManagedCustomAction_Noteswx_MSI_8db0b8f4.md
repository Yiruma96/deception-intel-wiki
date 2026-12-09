# [sample] Windows TA577 / QakBot EV 签名安装包 Noteswx.msi（WixSharp 托管自定义动作投递实样 · 8db0b8f4）

* **攻击类型**：其他用户行为诱骗（恶意商业代码签名 MSI 安装包投递与进程外托管自定义动作加载 / Signed Installer Social Engineering & Execution）
* **活跃时间与地区**：2024-01-25 首次捕获（MalwareBazaar 归档；MSI PKCS#7 RFC 3161 签名时间戳为 `2024-01-25T12:31:28Z`） · 面向企业 Windows 桌面终端；公开样本档案未披露具体受害地区、感染数量与涉案金额
* **涉事软件与样本**：
  * **诱饵安装包载体**：`Noteswx.msi`（Windows Installer OLE2 复合文档，实测 `1,540,096` 字节，基于 `WixSharp` 构建；内部属性 `ProductName=m_20240125_140651_4f3912d3af8e4ac7b34b7bd206647dfa`、`Manufacturer=6765`、`ProductVersion=1.0.0.0`、`ProductCode={AD248495-D7AF-464D-B91C-F3968EC74229}`、`UpgradeCode={B254B7DA-27A8-4A81-BFD9-FFD7293E6DDF}`、`UAC_REVEALER_ENABLED=true`）
  * **威胁团伙与恶意家族**：`TA577` / `QakBot`（`Quakbot`）
  * **EV 代码签名证书链（静态提取自本地 MSI）**：主体 `Ken Friedman AB`（瑞典 `Kalmar` / `Kalmar County`，注册号 `556982-0771`，Private Organization，有效期 `2023-12-26` 至 `2024-12-25`）；签发机构 `SSL.com EV Code Signing Intermediate CA RSA R3`（根证书 `SSL.com EV Root Certification Authority RSA R2`）；时间戳机构 `SSL.com Timestamping Unit 2022` / `SSL.com Timestamping Issuing RSA CA R1`
  * **托管自定义动作与内嵌特征**：`tiho_exe.cs!CustomActions.DownloadAndExecute`、`zzzzInvokeManagedCustomActionOutOfProcW`、`SfxCA.dll`、`CustomAction.config`、`Microsoft.Deployment.WindowsInstaller.CustomActionProxy`、`WixSharp.UI.CA.dll`、`rundll32.exe`
  * **SHA-256**：`8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TA577_(QakBot_Quakbot)_8db0b8f45f72_8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TA577_(QakBot_Quakbot)_8db0b8f45f726a96.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借邮件会话劫持与有效 EV 签名投递 MSI 安装包

* **行为序列与强迫交互**：
  1. 依据原档案记录，`TA577` 团伙借劫持企业历史往来邮件会话投递名为 `Noteswx.msi` 的 Windows 安装包（1,540,096 字节）。
  2. 安装包携带由 `SSL.com EV Code Signing Intermediate CA RSA R3` 签发给瑞典企业 `Ken Friedman AB` 的扩展验证（EV）代码签名及 RFC 3161 时间戳（`2024-01-25 12:31:28Z`），借高信誉企业签名降低系统默认拦截概率。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文对话（交付载体以 `"Noteswx.msi"` 进行文档/记录类文件名伪装）。

#### 阶段 2：借标准 WixSharp 安装向导与 UAC 提示引导用户确认安装

* **行为序列与强迫交互**：
  1. 受害者双击打开 `Noteswx.msi` 后，安装包加载内嵌 `WixSharp.UI.dll` 与标准英文 WiX 本地化向导界面（包含欢迎页、许可协议 `EulaDlg`、目录选择 `BrowseDlg` 等流程），并启用 `UAC_REVEALER_ENABLED=true` 提示用户等待并切回 UAC 提权弹窗。
* **真实诱骗原话 / 界面文案**：

> **【WixSharp 安装向导与 UAC 提权引导文案（提取自本地 MSI 实样字符串池）】**
> * `"Please wait for UAC prompt to appear. If it appears minimized then activate it from the taskbar."`（英语：“请等待 UAC 提示出现。如果它被最小化，请从任务栏将其激活。”）
> * `"Click Next to continue or Cancel to exit the Setup Wizard"`（英语：“点击“下一步”继续，或点击“取消”退出安装向导”）

#### 阶段 3：触发进程外托管自定义动作执行下载与激活

* **行为序列与强迫交互**：
  1. 用户确认安装并提权后，MSI 安装引擎并非仅释放静态文件，而是通过 `SfxCA.dll` 与 `zzzzInvokeManagedCustomActionOutOfProcW` 代理在进程外拉起托管自定义动作 **`tiho_exe.cs!CustomActions.DownloadAndExecute`**，并结合 `rundll32.exe` 执行后续载荷加载。
  2. 静态分析边界说明：该 OLE2 二进制容器内无明文 C2 域名或远端载荷 URL（远程端点的获取封装于托管动作编译体内），具体外联目标需在隔离沙箱动态执行或反编译内嵌托管程序集后确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`QakBot` 凭据与邮箱会话窃取

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属，落地后的 `QakBot` 载荷向合法系统进程注入或驻留，窃取企业邮箱历史会话链用于后续鱼叉扩散并接入勒索软件前置访问生态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **WixSharp 包装结构与 EV 签名伪装（提取自本地实样 `8db0b8f4...msi`，1,540,096 字节）**：
  * **标准向导与异常属性背离**：安装包内嵌完整 `WixSharp` 本地化向导模板与 `UAC_WARNING` 引导语，但其 `ProductName` 却为时间戳随机串 `m_20240125_140651_4f3912d3af8e4ac7b34b7bd206647dfa`，`Manufacturer` 仅为数字 `6765`，与 EV 证书主体 `Ken Friedman AB` 毫无关联。
  * **进程外托管动作机制**：利用 WiX DTF 框架的 `zzzzInvokeManagedCustomActionOutOfProcW` 与 `CustomAction.config` 将恶意下载逻辑（`tiho_exe.cs!CustomActions.DownloadAndExecute`）封装在 `.NET` 托管代理进程内执行，降低传统静态规则对 `.msi` 表项的可视性。
* **非功能性结构摘要与防御缓解**：

```text
Container / Builder : OLE2 (d0cf11e0) | 1,540,096 bytes | WixSharp / WixSharp.UI
MSI Properties      : ProductName="m_20240125_140651_4f3912d3af8e4ac7b34b7bd206647dfa" | Manufacturer="6765"
                      UAC_REVEALER_ENABLED="true"
Managed Action      : zzzzInvokeManagedCustomActionOutOfProcW -> tiho_exe.cs!CustomActions.DownloadAndExecute
EV Code Signature   : Subject="Ken Friedman AB" (SE, 556982-0771) | Issuer="SSL.com EV Code Signing Intermediate CA RSA R3"
                      TSA="2024-01-25T12:31:28Z" (SSL.com Timestamping Unit 2022)
```

  * **防御缓解**：不应因 MSI 持有有效 EV 代码签名而豁免审查；端侧策略应对 `Manufacturer` 为纯数字或 `ProductName` 呈随机哈希样式且调用 `zzzzInvokeManagedCustomActionOutOfProc` 的外部安装包提升风险等级，并在行为层拦截 `msiexec.exe` 托管自定义动作子进程派生网络下载与 `rundll32.exe` 执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `TA577_(QakBot_Quakbot)_8db0b8f45f726a96.msi` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce/](https://bazaar.abuse.ch/sample/8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce/)（来源池：`live_malwarebazaar`；原档案记录交付名 `Noteswx.msi`）
  * **SHA-256**：`8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TA577_(QakBot_Quakbot)_8db0b8f45f72_8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TA577_(QakBot_Quakbot)_8db0b8f45f726a96.msi`
  * **关联本地历史归档路径**：[8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8db0b8f45f726a96/8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.msi)；[8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.zip)
