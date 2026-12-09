# [sample] Windows 2026-12 WARDENStealer 共享目录伪装镜像 Newfolder.iso（IMAPI2 封装绕过 MotW 实样 · 573bf31d）

* **攻击类型**：其他用户行为诱骗（光盘镜像容器投递与 MotW 安全标记绕过 / Initial Access / Defense Evasion）
* **活跃时间与地区**：2026-12-02 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`；ISO 卷时间戳 `2026120201431400`） · 面向 Windows 办公终端；具体受害地区、感染量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **外层镜像载体**：`Newfolder.iso`（实测 `1,998,848` 字节，标准 ISO-9660 `CD001` 光盘镜像，卷标 `DRIVE_LOADER`，含 `IMAPI2 (1.0) ISO9660 FORMATTER` 制作标识；外层归档 ZIP SHA-256：`29d74edd04616c81f8c141a52a761311b1e05c085a0eadc9d0d893c79174ab50`）
  * **镜像内嵌文件与签名链**：根目录包含可执行程序 `Newfolder Reader.exe`（8.3 短名 `NEWFOL~1.EXE`）及并列运行时依赖 `MSI.DLL`、`MSVCP140.DLL`、`VCRUNTIME140.DLL`、`VCRUNTIME140_1.DLL`；静态包含 `Microsoft Windows Third Party Component CA 2013`、`Microsoft Windows Software Compatibility Publisher`、`DigiCert` 证书链及微软 PKI CRL/CRT 地址（未暴露恶意 C2 URL）
  * **恶意家族归属**：`WARDENStealer`（依据原档案与 MalwareBazaar 情报归属；注：内嵌可执行体呈不透明编译态，静态字节可见 `chrome.exe`、`msedge.exe`、`firefox.exe`、`AcroRd32.exe` 等路径特征，具体窃密外传链来自关联情报）
  * **SHA-256**：`573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WARDENStealer_573bf31de338_573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WARDENStealer_573bf31de338a66d.iso`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以中性共享目录命名投递 IMAPI2 封装 ISO 镜像

* **行为序列与强迫交互**：
  1. 攻击者经邮件或网盘渠道投递名为 `Newfolder.iso` 的光盘镜像（约 1.91 MiB / 1.95 MB），模仿企业协作中常见的普通共享文件夹压缩包以降低收件人排查意愿。
  2. 镜像采用 Windows 原生光盘刻录引擎 `IMAPI2 (1.0) ISO9660 FORMATTER` 构建，符合标准 ISO-9660 系统区与主卷结构，避免非标准打包格式触发边界网关异常告警。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录样本以中性文件命名 `"Newfolder.iso"` 诱骗收件人挂载查看，镜像内对应可执行程序命名为 `"Newfolder Reader.exe"`（卷标 `"DRIVE_LOADER"`），样本本身无网页登录框或权限弹窗文本。

#### 阶段 2：双击挂载虚拟光驱并剥离 MotW 安全隔离属性

* **行为序列与强迫交互**：
  1. 受害者在 Windows 资源管理器双击 `Newfolder.iso` 后，系统将其自动挂载为只读虚拟光驱。
  2. 经由 `.iso` 容器释放或直接访问虚拟光驱内的程序可剥离浏览器/邮件下载时附加的 Mark-of-the-Web（MotW）标记，削弱 SmartScreen 对未知二进制的拦截强度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：携带并列运行时库拉起内嵌可执行载荷

* **行为序列与强迫交互**：
  1. 用户双击运行虚拟光驱中的 `Newfolder Reader.exe` 后，程序依赖同目录下打包的 `MSI.DLL`、`MSVCP140.DLL` 及 `VCRUNTIME140*.DLL` 运行库在宿主环境无障碍启动。
  2. 静态分析边界说明：容器格式、内嵌文件清单及微软/DigiCert 证书链已在字节层核验，镜像中未见明文恶意 C2 回传地址，完整窃密与外联行为需动态沙箱或反汇编进一步证实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报归属的 `WARDENStealer` 凭据与钱包收割

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属，`WARDENStealer` 载荷运行后靶向读取 Chrome、Edge、Firefox 等浏览器凭据数据库、会话 Cookie 及加密钱包信息并外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **IMAPI2 容器封装、并列运行时依赖与 MotW 规避结构（提取自本地实样 `573bf31d...iso`，`1,998,848` 字节）**：
  * **核心对抗原理**：借助 Windows 原生 IMAPI2 引擎打包标准 ISO-9660 镜像，实现跨下载隔离区的 MotW 剥离，并通过随包附带 VC++ 运行时 DLL 确保内嵌窃密体在精简或老旧桌面环境中正常加载。

```text
Container       : ISO-9660 (CD001 @ 0x8001) | 1,998,848 bytes | VolID="DRIVE_LOADER"
Builder         : IMAPI2 (1.0) ISO9660 FORMATTER (2026-12-02)
Root Entries    : Newfolder Reader.exe (NEWFOL~1.EXE) + MSI.DLL, MSVCP140.DLL, VCRUNTIME140*.DLL
Cert / Strings  : Microsoft/DigiCert PKI CRL/CRT chains; browser/PDF strings (chrome/msedge/firefox)
```

* **防御缓解**：对外部来源的 `.iso` 文件在未挂载前实施递归静态解包与内嵌 PE 查验；主机端对虚拟光驱盘符拉起的未信可执行体实施严格执行限制，并在其尝试访问浏览器敏感存储路径时触发行为阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案及本地实样 `WARDENStealer_573bf31de338a66d.iso` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a/](https://bazaar.abuse.ch/sample/573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a/)（来源池：`live_malwarebazaar`；原档案记录交付名 `Newfolder.iso`）
  * **SHA-256**：`573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a`（加密归档 ZIP SHA-256：`29d74edd04616c81f8c141a52a761311b1e05c085a0eadc9d0d893c79174ab50`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WARDENStealer_573bf31de338_573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WARDENStealer_573bf31de338a66d.iso`
  * **关联本地历史归档路径**：[573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.iso](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/573bf31de338a66d/573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.iso)；[573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.zip)
