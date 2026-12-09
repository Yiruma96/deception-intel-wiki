# [sample] 朝鲜 Lazarus RustyAttr 商业协同讨论文档伪装载荷（Tauri/Rust 跨平台 Universal Fat Mach-O 实样）

* **攻击类型**：APT 定向鱼叉投递（商业协同文档伪装 `.app` + Tauri/Rust 桌面外壳与 `NSAppleScript`/钥匙串调用能力实样）
* **活跃时间与地区**：2024–2025 年（归档分析于 2026-12-07） · 归属朝鲜 Lazarus / BlueNoroff 面向投资及 Web3 从业者的定向渗透行动（原文未披露具体国家、发案数量与感染规模）
* **涉事软件与样本**：伪装应用归档内路径 `RustyAttr/Discussion Points for Synergy Exploration.app/Contents/MacOS/AwesomeTemplate`；解包核心可执行文件 `AwesomeTemplate`（20,387,920 字节 Universal Fat Mach-O，SHA-256：`176e8a5a7b6737f8d3464c18a77deef778ec2b9b42b7e7eafc888aeaf2758c2d`）；原始归档 `RustyAttr.zip`（标注 SHA-256：`1228e9a7d6aceb5b1549b274e48d16a7ae449d252a5f077bd974f6e39d1177f9`）；档案记载元数据关联标识 `com.tauri.awesome` 及企业开发者签名 `Developer ID Application: TANGENT TECHNOLOGIES PRIVATE LIMITED (4JD8PRGDX9)`（注：解包单文件 `AwesomeTemplate` 静态二进制提取结果中未独立检出证书链，需以完整 `.app` 包归档为准）；恶意家族 `Lazarus-RustyAttr`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Lazarus-RustyAttr_176e8a5a7b67_RustyAttr.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Lazarus-RustyAttr_176e8a5a7b6737f8.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业协同讨论文档鱼叉投递

* **行为序列与强迫交互**：
  1. 攻击者将 20.4 MB 的 Tauri/Rust 编译桌面应用包装为名为 `Discussion Points for Synergy Exploration.app` 的商业协同讨论文档样式应用（主可执行文件为默认模板名 `AwesomeTemplate`），借商务合作交流或会议资料名义向目标高管及技术人员定向投递。
  2. 依托高达 20.4 MB 的 Universal Fat Mach-O 体积及正常桌面应用框架，使可执行包在文件名称与外观呈现上贴近办公协作软件或文档查看器。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵应用命名（归档内 `.app` 包名）】**
> * `"Discussion Points for Synergy Exploration.app"`（“协同探索讨论要点.app”）

#### 阶段 2：借合法企业签名与 WebView 界面降低戒心并运行

* **行为序列与强迫交互**：
  1. 在完整归档情报记载中，该应用关联企业级 Apple Developer ID 签名 `TANGENT TECHNOLOGIES PRIVATE LIMITED (4JD8PRGDX9)` 与默认 Bundle ID `com.tauri.awesome`，借可信开发者身份绕过或削弱 Gatekeeper 阻断提示；`RustyAttr` 家族另结合文件扩展属性（`xattr`）隐藏并读取后续恶意脚本（解包单文件 `AwesomeTemplate` 自身未含扩展属性与 `.app` 外层资源，需在完整归档包及运行期观测）。
  2. 受害者双击运行后，二进制链接 `AppKit` 与 `WebKit` 框架构建内嵌 WebView 窗口以展示伪装文档或协作页面，全程不弹出传统密码框，依靠“正在查看商业合作文档”的表层交互掩护后台动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发 `NSAppleScript`、剪贴板操作与网络探测能力

* **行为序列与强迫交互**：
  1. 二进制符号表显示其通过 `objc2` Rust 绑定导入了 `_OBJC_CLASS_$_NSAppleScript`，具备在运行时拉起 `osascript` / AppleScript 脚本的执行通道。
  2. 同时静态链接 `_NSPasteboardTypeString` 以及 `objc2_app_kit::__NSPasteboard` 的 `clearContents` 与 `writeObjects` 绑定，可在后台清空并覆写系统剪贴板。
  3. 进一步调用 `system_configuration::network_configuration::SCNetworkService`、`SCNetworkInterface` 及 `SCNetworkReachability` 接口探测宿主网络配置与连通性，为后续外联与二阶段通信做准备（具体脚本正文与 C2 端点未在本单文件静态字节中明文暴露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：钥匙串凭据访问与敏感数据窃取

* **行为序列与强迫交互**：
  1. 在本地解包二进制 `AwesomeTemplate` 的符号表中直接检出 Rust `security_framework::os::macos::keychain_item::SecKeychainItem` 绑定及 `/System/Library/Frameworks/Security.framework/Versions/A/Security` 动态链接，具备访问 macOS 钥匙串（Keychain）敏感凭据的代码路径。
  2. 结合 `Lazarus / RustyAttr` 家族同源攻击行为，载荷在获取系统权限或脚本执行后进一步搜集钥匙串条目、浏览器及加密货币钱包数据并回传控制端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat Mach-O 结构与导入符号取证（`AwesomeTemplate`，20,387,920 字节）**：
  * 文件头 magic 为 `cafebabe00000002`（双架构 Universal Fat Mach-O），`x86_64` 切片含 31 条加载命令、25,682 个符号，链接 `Security.framework`、`SystemConfiguration.framework`、`AppKit` 与 `WebKit`。
  * 关键实测符号锚点如下：

```text
# AppleScript / osascript 执行能力
_OBJC_CLASS_$_NSAppleScript (via objc2_app_kit Rust 绑定)

# 剪贴板读写接口
_NSPasteboardTypeString
objc2_app_kit::__NSPasteboard::clearContents
objc2_app_kit::__NSPasteboard::writeObjects

# 钥匙串条目访问接口
security_framework::os::macos::keychain_item::SecKeychainItem (Drop 实现)
/System/Library/Frameworks/Security.framework/Versions/A/Security

# 网络配置与可达性探测
system_configuration::network_configuration::SCNetworkService
system_configuration::network_configuration::SCNetworkInterface
SCNetworkReachability
```

* **静态对抗特征**：
  * **Rust + Tauri 编译体膨胀与符号混合**：20.4 MB 的双架构 Universal Fat 编译产物内部混入大量 Tauri/WebView 与标准库符号（超 2.5 万个符号），大幅稀释传统静态字符串特征密度；单文件静态提取未暴露明文 C2 URL 或二阶段脚本正文。
  * **跨平台模板命名隐蔽**：采用通用 Tauri 模板名称 `AwesomeTemplate` 与 `com.tauri.awesome` 作为底层二进制与工程标识，外层再封装为商务文档主题 `.app` 名称进行定向投递。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 Objective-See 本地归档实样与静态逆向整理，关联父级事件档案：`[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS.md`）
* **真实下载样本**：
  * 来源池：Objective-See 公开恶意样本归档库（本地归档 `RustyAttr.zip`，标注 SHA-256：`1228e9a7d6aceb5b1549b274e48d16a7ae449d252a5f077bd974f6e39d1177f9`）
  * 核心样本 SHA-256：`176e8a5a7b6737f8d3464c18a77deef778ec2b9b42b7e7eafc888aeaf2758c2d`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Lazarus-RustyAttr_176e8a5a7b67_RustyAttr.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Lazarus-RustyAttr_176e8a5a7b6737f8.bin`
  * 语料库离线归档路径：[AwesomeTemplate](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/176e8a5a7b6737f8/AwesomeTemplate)
