# [sample] macOS AMCleaner（UnPackNw）有效企业签名隐身推广安装器与联盟像素回传剖析（98d64c6b9836）

* **攻击类型**：高危权限诱导 · macOS 有效 Apple Developer ID 签名滥用 + WebKit 内嵌推广流氓软件（PUP）捆绑分发
* **活跃时间与地区**：收录于 `ObjectiveSee_Local` 持久化恶意样本库 · 地区与具体感染规模原样本档案未披露
* **涉事软件与样本**：伪装清理/解包工具套件 `AMCleaner`（载荷二进制 `AMCleaner/UnPackNw.app/Contents/MacOS/UnPackNw`，`102,464` 字节，`Mach-O x86_64`） · 有效企业签名证书链 `Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)` · Signing / Bundle ID `com.techyutils.UnPack`（原样本档案记录 `LSUIElement=True`） · Entitlement `com.apple.security.get-task-allow` · 联盟跟踪上报 URL `hxxp://trk[.]entiretrack[.]com/trackerwcfsrv/tracker[.]svc/trackOffersAccepted/?q=pxl=SRC4351_SRC4253_SRC2113&x-count=1&utm_source=srchofr` · 主载荷 SHA-256 `98d64c6b98364f8cd408510a2217e920b5c10417d513db561b91f55f71591593`（归档 `AMCleaner.zip` SHA-256 `71b4ffe3e14818cd78c83f8262c8f18a23bd2c95a5dcf3d26388a33309da402d`） · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/AMCleaner_98d64c6b9836_AMCleaner.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/AMCleaner_98d64c6b98364f8c.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以清理工具外衣与有效 Developer ID 签名通过初检

* **行为序列与强迫交互**：
  1. 攻击链通过 `AMCleaner` 清理/优化工具安装包（归档 `AMCleaner.zip`）分发安装器 `UnPackNw.app`。
  2. 由于主载荷 `UnPackNw` 持有真实的 Apple 企业签名 `Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)`（`signing_id=com.techyutils.UnPack`），能够在常规 macOS Gatekeeper 签名校验中直接通过初检放行。
  3. 原样本档案记录其 `Info.plist` 配置 `LSUIElement=True` 以隐藏 Dock 图标并在后台运行（注：局部二进制静态切片中未直接读取到完整 `Info.plist` 键值，此特征源自原始档案记录）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（具体推广界面文案在二进制内经过 `enncryptDecryptString:` / `encryptDecryptOperation:forDict:` 方法加密处理，静态不可明文直读）。

#### 阶段 2：WebKit 桥接加载推广 Offer 墙并诱导捆绑接受

* **行为序列与强迫交互**：
  1. `UnPackNw` 链接 `AppKit`、`WebKit` 与 `CoreServices` 框架，通过 `WebView` 加载动态推广内容，并实现 `webView:windowScriptObjectAvailable:` 与 `webView:didFailLoadWithError:forFrame:` 等 JavaScript 桥接回调，向内嵌网页暴露原生调用能力。
  2. 在软件推荐/推广墙交互中诱导用户接受捆绑推荐软件，通过 `enncryptDecryptString:` 与 `encryptDecryptOperation:forDict:` 解密配置与提示文本后驱动下一步安装流转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（Offer 弹窗原文经字符串加密函数保护且推广内容由 WebView 动态加载，样本静态字节中无明文展示文案）。

#### 阶段 3：调用 `NSTask` 落地执行并回传 `entiretrack` 联盟转化像素

* **行为序列与强迫交互**：
  1. 在目标目录解析与文件写入阶段，程序调用 `URLForDirectory:inDomain:appropriateForURL:create:error:` 与 `writeToURL:atomically:encoding:error:` 定位目录并落盘下载内容，同时导入 `_OBJC_CLASS_$_NSTask` 具备拉起外部命令或子进程执行安装解包的能力。
  2. 完成推广接受动作后，程序调用 `fireTrackOffersInstalledForPXL:` 等方法，向广告联盟归因接口 `hxxp://trk[.]entiretrack[.]com/trackerwcfsrv/tracker[.]svc/trackOffersAccepted/` 上报带有推广渠道号（`pxl=SRC4351_SRC4253_SRC2113`、`x-count=1`、`utm_source=srchofr`）的转化像素完成计费变现。
  3. 静态字节事实边界说明：经对主二进制 `UnPackNw`（`102,464` 字节）字节级核验，其明文行为字符串聚焦于 `entiretrack.com` 广告联盟转化像素上报、WebKit JS 桥接及加密/进程执行接口，属有效签名的 PUP（潜在不受欢迎程序）捆绑推广组件；静态字节中未发现直接读取 macOS 钥匙串或窃取浏览器加密货币钱包的硬编码路径或代码特征。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与有效企业签名链**：
  * 主载荷 `UnPackNw` 为未加密的 `Mach-O x86_64` 可执行文件（魔数 `cffaedfe07000001`），体积 `102,464` 字节，包含 `736` 个符号（`sym_count=736`）。
  * 内嵌完整 Apple 信任证书链：`Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)`，`code_sig.signing_id = "com.techyutils.UnPack"`，携带 entitlement `com.apple.security.get-task-allow`。
* **关键框架、ObjC 方法与网络归因锚点**：
  * **链接框架与子进程能力**：链接 `AppKit`、`WebKit`、`CoreServices`，导入 `_OBJC_CLASS_$_NSTask`。
  * **WebKit JS 桥接与本地写盘**：`webView:windowScriptObjectAvailable:`、`webView:didFailLoadWithError:forFrame:`、`URLForDirectory:inDomain:appropriateForURL:create:error:`、`writeToURL:atomically:encoding:error:`。
  * **字符串加密与推广上报方法**：`enncryptDecryptString:`、`encryptDecryptOperation:forDict:`、`fireTrackOffersInstalledForPXL:`。
  * **明文联盟归因端点**：`hxxp://trk[.]entiretrack[.]com/trackerwcfsrv/tracker[.]svc/trackOffersAccepted/?q=pxl=SRC4351_SRC4253_SRC2113&x-count=1&utm_source=srchofr`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附公开外部研究网页链接（源自 Objective-See 公开恶意样本库本地归档）。
* **真实下载样本**：
  * 主载荷 SHA-256：`98d64c6b98364f8cd408510a2217e920b5c10417d513db561b91f55f71591593`
  * 归档包 `AMCleaner.zip` SHA-256：`71b4ffe3e14818cd78c83f8262c8f18a23bd2c95a5dcf3d26388a33309da402d`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/AMCleaner_98d64c6b9836_AMCleaner.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/AMCleaner_98d64c6b98364f8c.bin`
