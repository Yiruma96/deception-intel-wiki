# [sample] WinJS_MetaStealer_2026Apr_5MB_DocumentPDF72_31ef50ba（2026-04-01 伪装 PDF 编号附件 Document.PDF_72.js：5.92 MB 混淆脚本内嵌 OLE2 封装安装器实样）

* **攻击类型**：其他用户行为诱骗（双扩展名文档诱饵与离线复合容器走私 · Defense Evasion / Execution） · 借 `.PDF_72.js` 伪装商业 PDF 编号附件，通过超大体积十六进制算术混淆脚本内嵌 Base64 编码 OLE2/MSI 复合文档实施离线投递
* **活跃时间与地区**：2026-04-01 首次捕获（MalwareBazaar 归档） · 面向 Windows 桌面端商贸用户；原档案未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原始交付文件名 `Document.PDF_72.js`（Windows JScript 脚本，体积 `5,924,778` 字节，无代码签名）
  * **内嵌复合文档结构**：脚本首部常量 `var eqa` 解码为 `1,343,488` 字节 Microsoft OLE2 复合文档（`Magic = d0cf11e0a1b11ae1`），内部实为 `MSI Wrapper (11.0.53.0)`（`EXEMSI.COM`）构建的 MSI 安装包，元数据伪装为 `Microsoft Corporation` / `Microsoft .NET Runtime - 6.0.3 (x64) 48.15.37625.0`（`ProductCode {BD6A9B59-8F6D-47C2-8DBC-476EBDB7520A}`，封装程序 `nby2022.exe` 及后置脚本 `1.js`）
  * **恶意家族与标签**：`MetaStealer`（MalwareBazaar 归档标签：`js, MetaStealer`）
  * **诱饵外链特征**：外层脚本不含外部 URL 与密码输入界面；内嵌 MSI 安装前置动作配置通过 Edge 浏览器打开诱饵文档 `hxxps://unec[.]edu[.]az/application/uploads/2014/12/pdf-sample[.]pdf`
  * **SHA-256**：`31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131`（原始加密归档 ZIP SHA-256：`518eac5f923bb9347564de92cd788f5147029a3657c79656d201c38b0d2d937c`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_31ef50baf936_31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_31ef50baf936f130.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`.PDF_72.js` 伪装文档投递与超大体积混杂绕过

* **行为序列与强迫交互**：
  1. 攻击者使用带 `.PDF_72` 字样的文件名 `Document.PDF_72.js` 冒充商贸 PDF 编号文件投递给目标用户，利用系统默认隐藏扩展名或视觉惯性诱导双击运行。
  2. 脚本以 `5.92 MB` 巨型纯文本形态离线内联全部二进制复合文档，无需在首跳外联下载，从而避开基于网关附件类型校验与网络 URL 信誉的拦截。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件或消息正文的话术内容。

#### 阶段 2：算术混淆解包与 MSI Wrapper 安装器伪装触发

* **行为序列与强迫交互**：
  1. 脚本经 `wscript.exe` 启动后，通过第二行高密度十六进制算术表达式与空 `catch` 异常捕获块完成运行时解混淆，将首行超大 Base64 常量还原为完整 MSI 安装包并触发安装流程。
  2. 内嵌 MSI 安装包伪装为合法微软组件 `Microsoft .NET Runtime - 6.0.3 (x64)`，同时借由 `MSI Wrapper` 安装前自定义动作拉起 Edge 浏览器展示远端正常 PDF 样张，掩护安装过程减少用户疑虑。
* **真实诱骗原话 / 界面文案**：

> **【内嵌 MSI 安装包伪装产品标识（静态元数据实测）】**
> * `"Microsoft .NET Runtime - 6.0.3 (x64)"`（英语，安装包显示产品名称：“Microsoft .NET 运行时 - 6.0.3 (x64)”）
> * `"Microsoft Corporation"`（英语，伪造发布厂商名称：“微软公司”）

#### 阶段 3：封装载荷释放与窃密运行边界

* **行为序列与强迫交互**：
  1. 安装包装入 `nby2022.exe` 与后置文件 `1.js`（依据 MalwareBazaar 情报归类为 `MetaStealer` 信息窃密家族，用于收割终端浏览器、邮箱与加密钱包凭据）。
  2. 静态分析边界说明：当前静态核验已直接解出 `1.34 MB` 内嵌 OLE2/MSI 复合文档及内部配置属性；封装程序 `nby2022.exe` 的具体窃密逻辑与 C2 地址需对提取后的二进制在沙箱进一步分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互话术（外层脚本及安装配置中均未见自定义密码输入框）。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2 复合文档 Base64 头与 MSI Wrapper 属性锚点**：
  * 第 1 行超长常量以标准的 OLE2 魔数 Base64 序列起始，内部 MSI 属性表记录了封装结构与诱饵跳转配置：
```text
脚本首部常量签名: var eqa='0M8R4KGxGuEAAAAAAAAAAAAAAAAAAAAAPgAEAP7/DAAG...';
解码后 OLE2 规格: 1,343,488 bytes | Magic = d0cf11e0a1b11ae1
MSI Wrapper 关键属性: BZ.WRAPPERVERSION=11.0.53.0 | BZ.COMPANYNAME=EXEMSI.COM | BZ.BASENAME=nby2022.exe | BZ.INSTALLMODE=EARLY
诱饵打开动作配置: BZ.RUN_BEFORE_INSTALL_FILE=cmd -> msedge "hxxps://unec[.]edu[.]az/application/uploads/2014/12/pdf-sample[.]pdf"
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（防御规避 / 执行）**：结合“超大体积文件膨胀 + 首部 OLE2 容器 Base64 内联 + 尾部十六进制算术恒等式控制流混淆”，隐藏脚本落盘重建 MSI 安装器并通过合法浏览器打开正常 PDF 实施干扰的行为链路。
  * **防御缓解措施**：严格管控非签名 `.js` 脚本触发 `wscript.exe` 与 `msiexec.exe` 的权限；对文件名含 `.PDF_` 等双扩展特征且内嵌 `0M8R4KGxGuE` 复合文档头的兆字节级脚本实施静态阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原样本档案与本地归档实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131`）：[https://bazaar.abuse.ch/sample/31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131/](https://bazaar.abuse.ch/sample/31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_31ef50baf936_31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_31ef50baf936f130.js`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31ef50baf936f130\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js`；`C:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip`（解压密码 `infected`）
