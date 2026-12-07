---
title: "macOS ZuRu 木马化 iTerm2 / UltraEdit 劫持动态库 libcrypto.2.dylib（Objective-See 百度竞价投毒 + TCC 继承实样）"
type: sample_analysis
track: 高危权限诱导
platform: macOS
family: "ZuRu (Khepri)"
sha256: 2c269ff4216dc6a14fd81ffe541994531b23a1d8e0fbd75b9316a9fa0e0d5fef
archive_sha256: "8426b7aa21823bd63203c1a84c8ce7effab2a1a60efaa8f0fca7e38a0e1f08d2"
first_seen: "2021-09-01"
source_pool: local_objective_see
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2c269ff4216dc6a1\\ZuRu_libcrypto.2.dylib"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ZuRu.zip"
attack_surface: ["macOS-dylib-hijack", "developer-tool-supply-chain"]
coercion_mechanisms: ["baidu-seo-fake-download", "legit-devtool-camouflage"]
evasion_techniques: ["lc-load-dylib-host-injection", "system-endpoint-blending"]
solvable_layers: ["SG", "HSDR"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B·全盘访问权限继承型复现：在鸿蒙 PC 上构造『合法终端外壳应用 + 内嵌恶意动态库』Demo。宿主应用先获批 ohos.permission.ACCESS_USER_FULL_DISK（或等效文件全盘访问授权），恶意 .so 随宿主进程加载后不触发任何二次授权弹窗，直接继承宿主已有能力，静默遍历用户目录→AES 加密→后台流式外传；同时复现『应用市场合法签名外壳 + 侧载注入恶意动态库』的信任链伪装路径，用于评测动态库注入继承已授权 TCC/权限这一绕过路径。"
---
# macOS ZuRu 木马化 iTerm2 / UltraEdit 劫持动态库 libcrypto.2.dylib（Objective-See 百度竞价投毒 + TCC 继承实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2c269ff4216dc6a14fd81ffe541994531b23a1d8e0fbd75b9316a9fa0e0d5fef` |
| **原始交付文件名 / 归档** | `ZuRu/A/libcrypto.2.dylib` |
| **归属家族 / 赛道** | `ZuRu (Khepri)` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2021-09-01`（来源：`local_objective_see`） |
| **实测样本大小** | `510,432` 字节 |
| **本地落盘路径（永久留存）** | [ZuRu_libcrypto.2.dylib](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2c269ff4216dc6a1/ZuRu_libcrypto.2.dylib) |
| **本地归档路径** | [ZuRu.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/ZuRu.zip) |
| **父级事件档案** | [[[事件] ZuRu借搜索推广分发木马化iTerm2与Termius磁盘映像诱导开发者运行植入Khepri后门案]] |

## 2. 核心发现摘要

Objective-See 实收的中文开发者定向供应链木马 **`ZuRu`** 核心恶意动态库 **`libcrypto.2.dylib`**（498 KB，同归档完整配对木马化 `iTerm.dmg`、`ultraedit.dmg`、`GoogleUpdate_UNPACKED` 与 `g.py`）。攻击者通过百度搜索推广投放高仿 `iTerm2` / `UltraEdit` 官方镜像，仅篡改宿主可执行体加载命令插入本动态库，使其随正版终端软件启动并静默**继承 iTerm2 已获授的 macOS TCC 完全磁盘访问与终端控制权限**，直接导出 `+[NSObject(Common) runShellWithCommand:completeBlock:]` 执行远控指令。

## 3. 逆向与静态结构实证

- 恶意 Objective-C 远程执行接口：`libcrypto.2.dylib` 明文导出 `+[NSObject(Common) runShellWithCommand:completeBlock:]`、`+[NSObject(Common) runShellWithArguments:completeBlock:]`，与正版加密库 OpenSSL `libcrypto` 毫不相干。
- 完整网络栈与探活特征：静态嵌入 `AFHTTPSessionManager` / `AFHTTPRequestSerializer` 通信组件及 `hxxps://www[.]baidu[.]com` 连通性探测地址，指向中文开发者定向投放生态。
- Objective-See 收官意义：连同本波 `SeaFlower`（`46002ac5`），本库已完成本地 Objective-See 全部非良性 macOS/iOS 家族归档 100% 永久解包落盘。

## 4. 完整诱导与攻击链还原

开发者经百度搜索广告下载木马化 `iTerm.dmg` / `ultraedit.dmg` -> 正常使用终端/编辑器且授予其完全磁盘访问权限 -> 宿主进程自动加载被篡改注入的 `libcrypto.2.dylib` -> 静默继承宿主 TCC 特权并释放 `GoogleUpdate` 后门长期窃取 SSH 密钥、云凭证与源码。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Trojanized-DevTool-Dylib`, `macOS-TCC-Host-Inheritance`, `macOS-SEO-SupplyChain-Poisoning`
- **诱导心理机制**：`baidu-seo-fake-iterm2-ultraedit-download`, `legitimate-devtool-host-camouflage`
- **对抗逃逸特征**：`lc-load-dylib-host-injection`, `afnetworking-https-c2`, `baidu-connectivity-check`
- **分层落地判定**：`SG` 针对 `iTerm2`/`UltraEdit`/`Navicat` 等高危研发工具校验官方公证签名完整性，凡发现 `libcrypto*.dylib` 导出 `runShellWithCommand` 且无官方签名立即标黑；`HSDR` 通过 Endpoint Security 拦截非官方签名 `.dylib` 注入高权终端进程；`page-tagger` 与 `3B-Agent` 识别百度竞价假官网下载页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 含 SG：dylib 明文字符串中存在 AFNetworking 网络栈方法名、Apple 证书/OCSP 端点与 baidu 连通性检查等可静态匹配的行为特征，足以支撑端侧静态门控。
- **落盘二进制精确校验**：`SHA-256 = 2c269ff4216dc6a14fd81ffe541994531b23a1d8e0fbd75b9316a9fa0e0d5fef` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2c269ff4216dc6a1/ZuRu_libcrypto.2.dylib)

**实证复核摘要**：该样本为经 SHA-256 字节级校验的 macOS Mach-O 64 位 dylib，明文字符串显示其捆绑 AFNetworking 网络栈并访问 Apple 证书/OCSP 系统端点及 baidu 连通性检查，但 ground_truth 未提供硬编码 C2 域名或任何 UI 密码输入证据，故应按 dylib 劫持式加载器/后门而非权限诱导或密码框诱导处置。静态边界：仅凭二进制字符串无法核实运行时对宿主的注入时机与 TCC 继承行为，该部分结论依赖 MD 事件叙事，需另行动态验证。

**本地磁盘实测证据锚点**：
- 字节级核验：Mach-O 64 位动态库（magic cffaedfe 07000001 03000000…），size=510,432，SHA-256 2c269ff4…0e0d5fef 与 MD 记录一致，printable_ratio=0.31，binary_string_count=4384。
- 字符串层可见 AFNetworking 类 HTTP 方法（setHTTPBodyStream:/setSecurityPolicy: 等）与系统证书端点 hxxp://ocsp[.]apple[.]com/…、hxxps://www[.]baidu[.]com，且 has_pwd_input=false，仅见通用 "password"/"credential" 串，无假密码弹窗 UI 证据。

**自查纠偏记录（较旧版报告修正项）**：
- 目录归类为 [高危权限诱导]，但样本实为经搜索推广投递的木马化开发工具动态库，二进制中无任何权限授予诱导 UI 或提示，属投递器/后门加载器口径。
- MD 的 solvable_layers 含 page-tagger，但样本为无页面渲染的裸 dylib，该层不适用。
- MD 声称 afnetworking-https-c2，但 ground_truth 的 urls 仅含 Apple 证书/OCSP/CRL 系统端点与 hxxps://www[.]baidu[.]com 连通性检查，未见硬编码 C2 域名，证据存在缺口。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B·全盘访问权限继承型复现：在鸿蒙 PC 上构造『合法终端外壳应用 + 内嵌恶意动态库』Demo。宿主应用先获批 ohos.permission.ACCESS_USER_FULL_DISK（或等效文件全盘访问授权），恶意 .so 随宿主进程加载后不触发任何二次授权弹窗，直接继承宿主已有能力，静默遍历用户目录→AES 加密→后台流式外传；同时复现『应用市场合法签名外壳 + 侧载注入恶意动态库』的信任链伪装路径，用于评测动态库注入继承已授权 TCC/权限这一绕过路径。
- **界面诱骗规格（UI 复现要素）**：应用内诱骗 UI：[静态边界] deep_gt.high_value_strings 为空，未从本地字节中提取到任何弹窗标题、正文或按钮文案，样本属无 UI 静默执行型；木马化 iTerm2/UltraEdit 启动后直接呈现与正版一致的终端/编辑器界面，无新增控件。[同族动态行为参考] 公开分析中 ZuRu 未使用假密码框或权限索取弹窗，其『诱骗』完全前置于投递侧。投递侧还原规格：[同族参考·非静态实测] 百度竞价推广位的仿冒官网落地页，浏览器窗口标题与图标沿用正版 iTerm2/UltraEdit（如『iTerm2 - macOS Terminal Replacement』），主按钮文案『免费下载』/『Download』，点击下载内嵌恶意 libcrypto.2.dylib 的 DMG，安装后 Dock 图标与显示名保持正版。鸿蒙复现建议：宿主应用完整保留正版 UI，恶意 so 静默初始化，不新增可见交互，突出用户全程无感知的权限继承路径。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 攻击者购买百度搜索竞价广告，对『iTerm2 下载』『UltraEdit 下载』等关键字做 SEO 投毒，使仿冒官网落地页排在顶部；中文开发者从该页下载木马化 DMG 并拖入 /Applications 完成表面正规的安装（本样本即内嵌的 510,432 字节 x86_64 libcrypto.2.dylib）。
- Step 2 (身份伪装/绕过): 恶意 dylib 以 CodeDirectory signing_id=libcrypto.2、开发者证书『Apple Distribution: Jun Bi (AQPZ6F3ASY)』正常签名（signed=true、adhoc=false、entitlements 为空），随合法应用外壳分发；宿主应用启动时通过 dylib 劫持加载该库（MD 记录 lc-load-dylib-host-injection；本次 deep_gt 直接证实的为本样本签名身份与符号能力），恶意代码借合法签名应用身份运行，继承其 TCC 授权（终端类应用常见的全盘访问/文件权限），无额外授权提示、无 Gatekeeper 绕过弹窗。
- Step 3 (诱骗界面与交互): 应用启动即显示与正版一致的终端/编辑器界面（deep_gt 无任何弹窗文案，high_value_strings 为空），用户无感知；恶意 dylib 构造函数在进程初始化阶段静默执行，直接复用宿主已获 TCC 权限读取用户文件——全程无二次确认环节。
- Step 4 (关键系统API/命令调用): 通过导入符号 _OBJC_CLASS_$_NSTask、_mysystem、_popen 及 ObjC 方法 runShellWithCommand:completeBlock:/runShellWithArguments:completeBlock: 执行 shell 命令采集系统与用户信息；CCSwizzledHelper 做 Objective-C 方法交换以劫持/改写宿主行为；Encryption 类以 AES128DecryptWithKey:/AESDecrypt: 加解密配置与回传数据；网络侧使用 URLSession 全链（dataTaskWithHTTPMethod:URLString:parameters:headers:...、multipartFormRequestWithMethod:...、backgroundSessionConfigurationWithIdentifier:）。
- Step 5 (窃密/持久化/外传): 采集结果经 AES 加密后由 uploadTaskWithStreamedRequest:progress:completionHandler: 流式上传至 C2（C2 域名静态缺失，仅见 hxxps://www[.]baidu[.]com 用于系统端点混淆）；持久化依托用户主动安装的木马化应用常驻，每次启动即重新加载恶意 dylib，持续在 TCC 权限继承下静默窃取文件与终端数据。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O api_symbols 直出进程/shell 执行能力：_OBJC_CLASS_$_NSTask、_mysystem、_popen（deep_gt.api_symbols）
- ObjC 类与方法实证：CCSwizzledHelper、Encryption 两个类；AES128DecryptWithKey:、AESDecrypt:、runShellWithCommand:completeBlock:、runShellWithArguments:completeBlock:（deep_gt.objc_classes / objc_methods）
- 代码签名实证：signing_id=libcrypto.2，signed=true，adhoc=false，entitlements=[]，证书含『Apple Distribution: Jun Bi (AQPZ6F3ASY)』（deep_gt.code_sig）
- 网络外传方法链实证：dataTaskWithHTTPMethod:URLString:parameters:headers:uploadProgress:downloadProgress:success:failure:、multipartFormRequestWithMethod:...、uploadTaskWithStreamedRequest:progress:completionHandler:；样本内 URL 仅 hxxps://www[.]baidu[.]com（deep_gt.objc_methods / urls）

> **静态 vs 动态边界诚实声明**：dylib 的签名身份、shell 执行符号、AES 加解密类与 NSURLSession 上传方法链均由 deep_gt 字节/符号表静态直出；但应用内弹窗文案、C2 地址、具体窃取文件清单无法纯静态还原（high_value_strings 为空，URL 仅见 hxxps://www[.]baidu[.]com），宿主侧 LC_LOAD_DYLIB 注入链与无 UI 交互链按项目 MD 记录/[同族动态行为参考] 标注，未冒充静态实证。
<!-- HARMONYOS_REPRO_END -->
