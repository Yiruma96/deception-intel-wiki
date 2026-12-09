# [sample] Windows_RustyStealer_ReleaseSheet_URL_RawIP80_EdgePDFIcon_202606_a49e4491（2026-06 假提单 ReleaseSheet.pdf.url：Edge PDF 图标伪装与 80 端口 WebDAV 远程执行实样）

* **攻击类型**：其他用户行为诱骗（Initial Access / Execution / Defense Evasion） · 航运放行单文档伪装快捷方式（`.url`）与 80 端口裸 IP WebDAV 远程可执行体拉起
* **活跃时间与地区**：2026-06-06 首次捕获（MalwareBazaar 归档，标签 `RustyStealer`） · 面向国际货运与外贸物流从业者的 Windows 终端；具体波及国家、感染数量与涉案金额未披露
* **涉事软件与样本**：
  * **记录交付文件名与体积**：`ReleaseSheet.pdf.url`（Windows InternetShortcut 快捷方式文件，实测体积 `240` 字节；加密归档 ZIP 体积 `479` 字节）
  * **恶意家族标注**：`RustyStealer`（注：240 字节 `.url` 仅承担图标伪装与远端启动指针功能，不含窃密本体字节；家族归属与交付文件名源自原档案及 MalwareBazaar 标签）
  * **图标伪装与远端载荷**：`IconFile=C:\Program Files (x86)\Microsoft\Edge\Application\msedge[.]exe`、`IconIndex=11`（借用 Edge 浏览器内嵌 PDF 图标）；远程指针 `file://\\2[.]27[.]160[.]147@80\share\Jun_agrm_rate_confirm_Bol_Jun5[.]exe`
  * **样本 SHA-256**：`a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2`（加密归档 ZIP SHA-256：`859ccbbcbbb2c49bd75291e9f673dfdc07ea42e5e28d5e2f5401c6fd2dc4b980`）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RustyStealer_a49e44914ab0_a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RustyStealer_a49e44914ab0817e.url`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：航运放行单命名与 Edge PDF 图标双层伪装

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者围绕外贸海运放行单业务场景，将快捷方式命名为 `ReleaseSheet.pdf.url`（配合 Windows 默认隐藏已知 `.url` 扩展名的视图特性呈现为 PDF 文件）。
  2. 快捷方式内指定本地 Edge 可执行文件第 11 号图标索引，使文件在资源管理器中显示为标准 Edge PDF 文档图标，诱导外贸人员双击打开；内部不含任何登录框或文本弹窗。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案与实样指针）】**
> * `"ReleaseSheet.pdf.url"`（英语：“放行单.pdf.url”，源自原档案记录）
> * `"Jun_agrm_rate_confirm_Bol_Jun5.exe"`（英语：“6 月协议运价确认提单_6 月 5 日”，源自实样远程文件名）

#### 阶段 2：80 端口 WebDAV UNC 挂载穿透 SMB 防火墙

* **行为序列与强迫交互**：
  1. 受害者双击快捷方式后，系统解析 `URL` 字段中的 `file://\\2[.]27[.]160[.]147@80\share\...` 语法。
  2. 借助 `@80` 端口后缀，Windows WebClient 服务绕过企业边界防火墙对默认 TCP 445（SMB）端口的封锁，转经 HTTP 80 端口无感挂载公网裸 IP 远程共享目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程拉起窃密可执行体

* **行为序列与强迫交互**：
  1. 资源管理器直接从已挂载的远程 WebDAV 目录启动 `Jun_agrm_rate_confirm_Bol_Jun5[.]exe`。
  2. 依据原档案及 MalwareBazaar 归类，该远程可执行体对应 Rust 编写的 `RustyStealer` 凭据窃密木马，用于收割浏览器密码、Cookie 及邮件客户端凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **InternetShortcut 图标劫持与 WebDAV 指针结构（提取自本地实样静态核验，已去活并略去可执行语法）**：
  * **关键配置摘要**：实测 `240` 字节明文 `[InternetShortcut]` 配置结构中，同时利用系统浏览器内置资源图标完成视觉欺骗与跨端口远程执行指针重定向：

```ini
[InternetShortcut]
IconIndex=11
IconFile=<Windows本地 Edge 路径>\msedge[.]exe
URL=<指向裸 IP 2[.]27[.]160[.]147@80 WebDAV 共享目录下的 .exe 远程执行路径>
```

  * **对抗原理与防御缓解措施**：通过合法浏览器图标索引掩盖 `.url` 风险并规避常规 445 端口出站阻断。防御侧应在邮件及压缩包网关直接拦截或剥离 `.url` 快捷方式附件；静态检测重点识别同时引用系统浏览器/Office 图标并包含 `file://\\` 裸 IP 或 `@80`/`@SSL` UNC 路径的快捷方式；终端侧禁用非必要 WebClient 服务并阻断资源管理器直接从 WebDAV 远程路径拉起未签名可执行体。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2/](https://bazaar.abuse.ch/sample/a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2/)（来源池：`live_malwarebazaar` · 记录交付名 `ReleaseSheet.pdf.url`）
  * **完整 SHA-256**：`a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2`（加密归档 ZIP SHA-256：`859ccbbcbbb2c49bd75291e9f673dfdc07ea42e5e28d5e2f5401c6fd2dc4b980`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RustyStealer_a49e44914ab0_a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RustyStealer_a49e44914ab0817e.url`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a49e44914ab0817e\a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.url`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a49e44914ab0817e\a49e44914ab0817e0851039c1b41ab6e7022a26b9b4a083e39f2a789764124f2.zip`
