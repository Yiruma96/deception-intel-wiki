# [sample] ZuRu（2c269ff4）借搜索推广木马化 iTerm2 与 UltraEdit 并通过 libcrypto.2.dylib 劫持继承 TCC 权限样本剖析

* **攻击类型**：高危权限诱导 · macOS 开发者工具供应链木马化（`LC_LOAD_DYLIB` 动态库劫持 `libcrypto.2.dylib`）与宿主 TCC 完全磁盘访问权限继承
* **活跃时间与地区**：首次捕获于 2021 年 9 月 1 日，收录于 Objective-See 在野恶意样本归档（本机分析日期 2026-12-07）· 面向中文 macOS 开发者群体定向投放
* **涉事软件与样本**：木马化仿冒软件 `iTerm2`（`iTerm.dmg`）与 `UltraEdit`（`ultraedit.dmg`）；同归档配套组件 `GoogleUpdate_UNPACKED`、`g.py`；恶意家族 `ZuRu`（又称 `Khepri`）；核心劫持动态库 `ZuRu/A/libcrypto.2.dylib`（64 位 `x86_64` Mach-O dylib，`510,432` 字节，已签名 `signed=true`、`adhoc=false`、`signing_id=libcrypto.2`，开发者证书 `Apple Distribution: Jun Bi (AQPZ6F3ASY)`，`entitlements=[]`，SHA-256 `2c269ff4216dc6a14fd81ffe541994531b23a1d8e0fbd75b9316a9fa0e0d5fef`）；原始归档 `ZuRu.zip`（SHA-256 `8426b7aa21823bd63203c1a84c8ce7effab2a1a60efaa8f0fca7e38a0e1f08d2`）；连通性探测端点 `hxxps://www[.]baidu[.]com`、证书端点 `hxxp://ocsp[.]apple[.]com/...`；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/ZuRu_(Khepri)_2c269ff4216d_ZuRu.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ZuRu_(Khepri)_2c269ff4216dc6a1.dylib`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：百度搜索竞价广告投毒与木马化开发工具分发

* **行为序列与强迫交互**：
  1. 攻击者针对中文 macOS 开发者常用的终端与编辑器工具购买百度搜索竞价广告（对「iTerm2 下载」「UltraEdit 下载」等关键词做 SEO 投毒），使仿冒官网落地页置顶展示。
  2. 受害者从高仿官网下载木马化的 `iTerm.dmg` 或 `ultraedit.dmg` 并按常规流程拖入 `/Applications` 目录安装；攻击者通过篡改宿主应用可执行文件的动态库加载命令（`LC_LOAD_DYLIB`），向应用包内植入伪装为 OpenSSL 加密库的 `libcrypto.2.dylib`（`510,432` 字节）。
  3. 实际签名检测显示，被 `ZuRu` 篡改重打包的 `UltraEdit.app` 主程序原有官方签名遭到破坏并呈现未签名状态（`errSecCSUnsigned`），而植入的恶意动态库 `libcrypto.2.dylib` 自身则使用开发者证书 `Apple Distribution: Jun Bi (AQPZ6F3ASY)` 进行正常签名（`signing_id=libcrypto.2`）。
* **真实诱骗原话 / 界面文案**：原文及静态二进制未保存仿冒官网下载页的完整 HTML 原文；已知涉事诱骗载体沿用正版 `iTerm2` / `UltraEdit` 名称、图标及下载入口形态。

![阶段 1 实景（本案实证）：Objective-See What's Your Sign 工具核验被 ZuRu 木马化的 UltraEdit.app 截图，显示「UltraEdit is not signed」及「Sign Auths: Unsigned ('errSecCSUnsigned')」](../../../../assets/samples/macos/ref_lab_objsee_zuru_unsigned_ultraedit.png)

#### 阶段 2：借宿主正常界面启动并静默继承 macOS TCC 权限

* **行为序列与强迫交互**：
  1. 受害者安装后正常启动木马化的 `iTerm2` 或 `UltraEdit`，应用直接呈现与正版一致的终端或文本编辑器主界面，不弹出任何额外权限诱导框或假密码对话框。
  2. 由于开发人员日常通常需要为终端或编辑器授予 macOS TCC「完全磁盘访问（Full Disk Access）」或受保护目录读取权限，宿主进程加载 `libcrypto.2.dylib` 后，恶意动态库构造函数随宿主进程初始化静默执行，直接继承宿主已获得的 TCC 权限而不触发系统二次授权提示。
* **真实诱骗原话 / 界面文案**：静态逆向确认动态库二进制中仅见通用 `"password"` / `"credential"` 字符串，无假密码输入弹窗或前端诱导 UI 文案。

![阶段 2 实景（机制参照）：macOS 系统针对受保护目录发起的 TCC 授权确认弹窗参照（图中以 TextMate 为例展示「"TextMate" would like to access files in your Desktop folder.」；ZuRu 借助动态库劫持合法开发者工具，直接继承宿主已获批的同类目录与全盘访问权限而免于二次弹窗）](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 3：Objective-C 方法交换与远控 Shell 执行

* **行为序列与强迫交互**：
  1. `libcrypto.2.dylib` 虽冒用 OpenSSL `libcrypto` 命名，实际与加密库无关，内部包含 `CCSwizzledHelper` 类用于执行 Objective-C 方法交换（Method Swizzling）以劫持或改写宿主行为，并包含 `Encryption` 类（提供 `AES128DecryptWithKey:`、`AESDecrypt:` 方法）对配置和采集数据进行加解密。
  2. 动态库直接导出远程指令执行方法 `+[NSObject(Common) runShellWithCommand:completeBlock:]` 与 `+[NSObject(Common) runShellWithArguments:completeBlock:]`，结合导入的 `_OBJC_CLASS_$_NSTask`、`_mysystem` 与 `_popen` 符号在宿主权限上下文中执行任意 Shell 命令，收集系统信息、SSH 密钥、云凭证及本地源码，并配合同归档 `GoogleUpdate_UNPACKED` 与 `g.py`（Khepri 后门）维持控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：网络连通性探测与加密数据流式外传

* **行为序列与强迫交互**：
  1. 动态库内置完整的 `AFNetworking` / `NSURLSession` HTTP 通信组件，包括 `AFHTTPSessionManager`、`AFHTTPRequestSerializer`、`setHTTPBodyStream:`、`setSecurityPolicy:`、`dataTaskWithHTTPMethod:URLString:parameters:headers:uploadProgress:downloadProgress:success:failure:`、`multipartFormRequestWithMethod:...`、`backgroundSessionConfigurationWithIdentifier:` 以及 `uploadTaskWithStreamedRequest:progress:completionHandler:`。
  2. 二进制明文包含 `hxxps://www[.]baidu[.]com`（用于中文网络环境下的连通性探测）以及 Apple 证书 OCSP/CRL 端点 `hxxp://ocsp[.]apple[.]com/...`；采集结果经 AES 加密后由流式上传接口传出。
  3. 静态分析边界说明：本 `libcrypto.2.dylib` 样本的明文字符串与 URL 列表中仅见上述 `baidu.com` 与 `ocsp.apple.com` 端点，未见硬编码 C2 域名，实际 C2 地址由外部配置或动态解密逻辑决定。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与代码签名实证**：
  * `ZuRu/A/libcrypto.2.dylib` 实测 `510,432` 字节，魔数 `cffaedfe 07000001 03000000`（64 位 `x86_64` Mach-O 动态库），`printable_ratio=0.31`、`binary_string_count=4384`。
  * 签名字段：`signed=true`、`adhoc=false`、`signing_id=libcrypto.2`、`entitlements=[]`，签署证书为 **`Apple Distribution: Jun Bi (AQPZ6F3ASY)`**。
* **关键 Objective-C 类、方法与导入符号**：
  ```objc
  // Objective-C 恶意类与远控/加解密接口
  CCSwizzledHelper
  Encryption:
    - AES128DecryptWithKey:
    - AESDecrypt:

  NSObject(Common):
    + runShellWithCommand:completeBlock:
    + runShellWithArguments:completeBlock:
  ```
  * **进程与命令执行导入**：`_OBJC_CLASS_$_NSTask`、`_mysystem`、`_popen`。
  * **网络栈方法链**：`AFHTTPSessionManager`、`AFHTTPRequestSerializer`、`setHTTPBodyStream:`、`setSecurityPolicy:`、`dataTaskWithHTTPMethod:URLString:parameters:headers:uploadProgress:downloadProgress:success:failure:`、`multipartFormRequestWithMethod:...`、`backgroundSessionConfigurationWithIdentifier:`、`uploadTaskWithStreamedRequest:progress:completionHandler:`。
* **明文 URL 与探测端点**：
  * `hxxps://www[.]baidu[.]com`（网络连通性探测）
  * `hxxp://ocsp[.]apple[.]com/...`（系统证书校验端点）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 Objective-See 归档之本地样本逆向分析；关联主事件档案为 `ZuRu` 借搜索推广分发木马化 `iTerm2` 与 `Termius` 植入 `Khepri` 后门案）
* **真实下载样本**：
  * `ZuRu/A/libcrypto.2.dylib` 主载荷（SHA-256：`2c269ff4216dc6a14fd81ffe541994531b23a1d8e0fbd75b9316a9fa0e0d5fef`）：[ZuRu_(Khepri)_2c269ff4216dc6a1.dylib](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ZuRu_(Khepri)_2c269ff4216dc6a1.dylib) / [ZuRu_libcrypto.2.dylib](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2c269ff4216dc6a1/ZuRu_libcrypto.2.dylib)
  * `ZuRu.zip` 归档包（SHA-256：`8426b7aa21823bd63203c1a84c8ce7effab2a1a60efaa8f0fca7e38a0e1f08d2`）：[ZuRu_(Khepri)_2c269ff4216d_ZuRu.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/ZuRu_(Khepri)_2c269ff4216d_ZuRu.zip) / [ZuRu.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ZuRu.zip)
