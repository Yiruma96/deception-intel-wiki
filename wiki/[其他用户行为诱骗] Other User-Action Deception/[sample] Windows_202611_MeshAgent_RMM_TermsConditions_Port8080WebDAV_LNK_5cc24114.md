# [sample] Windows 2026-11 MeshAgent 条款协议诱饵 8080 端口 WebDAV 远程直启 LNK 样本（terms_and_conditions.pdf.lnk · 5cc24114）

* **攻击类型**：其他用户行为诱骗（双扩展名文档图标伪装快捷方式与非标端口 WebDAV 远程直启 · 初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2026-11-04 首次捕获（MalwareBazaar 归档） · 面向 Windows 办公终端；原始档案未披露具体受害地域、感染数量或涉案金额
* **涉事软件与样本**：原始投递名 `terms_and_conditions.pdf.lnk`（`1,615` 字节 Windows 快捷方式；伪装引用 `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` 图标资源呈现 PDF 样式） · 家族归属 `MeshAgent-WebDAV-LNK`（MalwareBazaar 标签：`MeshAgent`） · 远程 WebDAV UNC 目标路径（已去活）：`\\thermesconditiona[.]icu@8080\file\terms_and_conditions[.]exe` · 样本 SHA-256：`5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06`（原始归档 ZIP SHA-256：`7ae95641973cbb5defb9437f2f4e5798b6e6edfea22ff0be897f1d9f1b8b349b`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MeshAgent-WebDAV-LNK_5cc241140c01_5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MeshAgent-WebDAV-LNK_5cc241140c015634.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商务条款协议双扩展名与 Edge 图标伪装投递

* **行为序列与强迫交互**：
  1. 攻击者投递命名为商务合同与服务条款文档样式的快捷方式 `terms_and_conditions.pdf.lnk`（体积仅 `1,615` 字节）。
  2. 实样内部将描述字段设为 `"Terms and Conditions"`，并将图标路径指向本机 `Microsoft Edge` 浏览器可执行文件，配合系统默认隐藏 `.lnk` 扩展名的视觉效果，使快捷方式在资源管理器中呈现为常规 PDF 文档图标，诱导受害者双击打开。
* **真实诱骗原话 / 界面文案**：

> **【快捷方式外部命名与内置属性描述（提取自本地实样）】**
> * `"terms_and_conditions.pdf.lnk"`（伪装成服务条款与协议 PDF 文档的双扩展名诱饵文件名）
> * `"Terms and Conditions"`（英语，内置于 LNK 属性描述字段的显示文本，意为“条款与条件”）

#### 阶段 2：触发 `@8080` 非标端口远程 WebDAV 共享访问

* **行为序列与强迫交互**：
  1. 受害者双击快捷方式后，Windows 外壳解析其中嵌入的 UNC 网络共享路径 `\\thermesconditiona[.]icu@8080\file\terms_and_conditions[.]exe`。
  2. 系统调用 WebClient 服务向外部域名的 `8080` 端口发起 WebDAV 请求，本地入口 LNK 文件本身不携带脚本代码或本地 PE 载荷，以规避基于本地邮件附件二进制扫描的拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程直启 `MeshAgent` 可执行载荷

* **行为序列与强迫交互**：
  1. 通过 WebDAV 共享映射直接拉起远端托管的 `terms_and_conditions[.]exe`；据原档案与 MalwareBazaar 情报归属，该程序为预配置的 `MeshAgent` 商业/开源 RMM 远控代理，实现零本地初始 EXE 落地的远程接管（LNK 实样内不含密码输入框或自定义授权弹窗）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **快捷方式结构与远程共享锚点（核验自本地实样 `5cc24114...lnk`，1,615 字节）**：

```text
Magic / Size : 4c00000001140200... (Windows Shell Link) | 1,615 bytes
Description  : "Terms and Conditions" (UTF-16LE)
Icon Spoof   : C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
Rel Hint     : .\terms_and_conditions.exe
UNC Target   : \\thermesconditiona[.]icu@8080\file\terms_and_conditions[.]exe (defanged)
```

* **对抗机制与防御缓解**：
  * **核心机理（初始访问 / 执行 / 防御规避）**：利用双扩展名与本机合法浏览器（Edge）图标资源进行文档外观拟态，并将实际可执行载荷托管在带有 `@8080` 端口标识的远程 WebDAV 共享中直接启动，绕过对本地附件或脚本命令行的静态特征扫描。
  * **防御缓解措施**：静态检测需解析 `.lnk` 二进制结构体中的 `LinkInfo` / `StringData` 字段，对包含公网域名及 `@<port>` WebDAV 语法的远程 `.exe` 目标直接阻断；终端应默认禁用非内网区域的 WebClient 远程执行能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样二进制结构核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06`）：[https://bazaar.abuse.ch/sample/5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06/](https://bazaar.abuse.ch/sample/5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06/)
  * 样本与归档校验：解包实样 SHA-256 `5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06`（`1,615` 字节）；原始加密归档 ZIP SHA-256 `7ae95641973cbb5defb9437f2f4e5798b6e6edfea22ff0be897f1d9f1b8b349b`（`771` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MeshAgent-WebDAV-LNK_5cc241140c01_5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MeshAgent-WebDAV-LNK_5cc241140c015634.lnk`
