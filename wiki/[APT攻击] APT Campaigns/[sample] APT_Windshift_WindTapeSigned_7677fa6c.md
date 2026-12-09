# [sample] APT_Windshift_WindTapeSigned_7677fa6c（Windshift APT 有效签名 WindTape/lsd.app：Developer ID 滥用与系统服务伪装）

* **攻击类型**：APT 定向间谍渗透（有效 Apple Developer ID 签名滥用 · 借自定义 URL 协议与系统守护进程名 `lsd` 伪装静默驻留）
* **活跃时间与地区**：中东定向间谍行动（构建环境标记为 macOS `10.12` / Xcode `0831`） · 中东地区（针对中东政府及高价值目标人物） · 实测主二进制 `lsd` 体积 `78,704` 字节，持有效 Apple 开发者证书绕过 Gatekeeper 拦截
* **涉事软件与样本**：
  * **威胁组织与家族**：`Windshift` / `WindTape`（`lsd.app`，图标资源名 `ACR_App`）
  * **应用 Bundle 标识与名称**：`CFBundleIdentifier = lock.com.lsd`，`CFBundleName = lsd`（冒充 macOS 系统 LaunchServices 守护进程 `lsd`），`NSUIElement = 1`（隐藏 Dock 图标静默运行）
  * **代码签名证书链**：`Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Caren Van (4F9G49SUXB)`（Team ID：`4F9G49SUXB`）
  * **高危 API 与机制**：`_LSSharedFileListCreate` / `_LSSharedFileListInsertItemURL` / `_kLSSharedFileListSessionLoginItems`（登录项持久化）、`NSTask`（`launchedTaskWithLaunchPath:arguments:` 拉起子进程）、`NSURLConnection`（`sendSynchronousRequest:returningResponse:error:` 同步 HTTP 下载）、`NSAppTransportSecurity: NSAllowsArbitraryLoads=true`
  * **SHA-256 哈希**：
    * 主载荷 `lsd`：`7677fa6c8c0739ae3bdd53332df4f045e273dfe7a1fddbc32b4fefc4cad16ed3`
    * 原始归档 `WindTape.zip`：`19fdeeb20ceffead1f71b14af95f5ca0d64e23ac7587d3a40afb9d71b72435cc`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WindTape-Windshift_7677fa6c8c07_WindTape.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WindTape-Windshift_7677fa6c8c0739ae.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉钓鱼链接诱导与 Safari 自动解压落地

* **行为序列与强迫交互**：
  1. **定向鱼叉链接投递**：Windshift 向中东目标发送定向钓鱼链接，诱导受害者使用 Safari 访问恶意网页并下载压缩归档包。
  2. **自动解压与自定义 URL Scheme 唤起**：配合 Safari 默认自动解压 ZIP 归档的机制，将内含恶意应用的压缩包解开落地；随后网页跳转触发自定义 URL Scheme，在无需受害者手动双击 `.app` 的情况下自动拉起恶意应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段鱼叉链接或网页诱饵的具体文字文案。

#### 阶段 2：有效开发者证书绕过 Gatekeeper 与系统名伪装

* **行为序列与强迫交互**：
  1. **合法签名信任透支**：恶意应用 `lsd.app` 携带由苹果官方签发的有效开发者证书 `Developer ID Application: Caren Van (4F9G49SUXB)`，成功规避 macOS Gatekeeper 对未签名或未知开发者应用的拦截弹窗。
  2. **系统守护进程名与无 Dock 伪装**：主二进制命名为 `lsd`（对应系统 LaunchServices Daemon 同名），`CFBundleIdentifier` 设为 `lock.com.lsd`，并在 `Info.plist` 中配置 `<key>NSUIElement</key><string>1</string>` 使其不在 Dock 栏和程序切换器中显示图标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（依赖合法代码签名与 `NSUIElement=1` 规避交互提示）。

#### 阶段 3：窗口静默隐藏与登录项持久化驻留

* **行为序列与强迫交互**：
  1. **AppKit 静默代理回调**：虽然包内保留 `Main.storyboardc` 界面框架，但主二进制未嵌入任何 `NSAlert`、`osascript` 提示或假系统密码框文案，并实现了 `applicationWillHide:` 与 `applicationDidHide:` 代理回调以支持应用静默隐藏运行。
  2. **写入登录项持久化**：载荷调用 LaunchServices 旧式登录项 API（`LSSharedFileListCreate` 与 `LSSharedFileListInsertItemURL`，目标列表 `kLSSharedFileListSessionLoginItems`），将自身写入当前用户的登录自启项中实现长期驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（静态逆向证实二进制内部不含弹窗或口令提示字符串）。

#### 阶段 4：同步 HTTP 拉取与子进程执行二阶段载荷

* **行为序列与强迫交互**：
  1. **关闭 ATS 限制发起同步下载**：`Info.plist` 显式声明 `NSAppTransportSecurity` 下的 `NSAllowsArbitraryLoads=true` 以放行明文 HTTP 流量；二进制内部通过 `NSURL`、`NSMutableURLRequest` 与 `NSURLConnection` 的 `sendSynchronousRequest:returningResponse:error:` 方法发起同步 HTTP 请求。
  2. **拉起子进程展开后续控制**：通过 `NSTask`（`setLaunchPath:` 与 `launchedTaskWithLaunchPath:arguments:`）拉起外部二进制或脚本子进程，完成二阶段载荷投递与后续窃密监控任务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`WindTape/lsd.app/Contents/Info.plist` 完整隐身与 ATS 放行配置（本地实样归档直接提取）**：
  * 配置 `NSUIElement=1` 隐藏 Dock 图标、`NSAllowsArbitraryLoads=true` 解除 macOS 强制 HTTPS 限制，并以 `lsd` / `lock.com.lsd` 冒充系统服务命名：
    ```xml
    <key>CFBundleIconFile</key>
    <string>ACR_App</string>
    <key>CFBundleIdentifier</key>
    <string>lock.com.lsd</string>
    <key>CFBundleName</key>
    <string>lsd</string>
    <key>NSAppTransportSecurity</key>
    <dict>
        <key>NSAllowsArbitraryLoads</key>
        <true/>
    </dict>
    <key>NSHumanReadableCopyright</key>
    <string>Copyright © 2016 imac. All rights reserved.</string>
    <key>NSMainStoryboardFile</key>
    <string>Main</string>
    <key>NSPrincipalClass</key>
    <string>NSApplication</string>
    <key>NSUIElement</key>
    <string>1</string>
    ```
* **Mach-O 代码签名链与高敏 API 符号锚点（实样 `lsd` `78,704` 字节逆向实测）**：
  * **完整证书链**：嵌入标准 X.509 签名链与 Apple CRL/OCSP 校验地址（`http://crl.apple.com/root.crl0`、`https://www.apple.com/appleca/0`），签署主体为 `Developer ID Application: Caren Van (4F9G49SUXB)`，CodeDirectory 标识为 `lock.com.lsd`。
  * **登录项持久化、子进程创建与网络下载导入符号**：
    ```text
    _LSSharedFileListCreate
    _LSSharedFileListInsertItemURL
    _kLSSharedFileListSessionLoginItems
    _kLSSharedFileListItemLast
    _OBJC_CLASS_$_NSTask
    _OBJC_CLASS_$_NSURLConnection
    _OBJC_CLASS_$_NSMutableURLRequest
    launchedTaskWithLaunchPath:arguments:
    setLaunchPath:
    sendSynchronousRequest:returningResponse:error:
    applicationWillHide:
    applicationDidHide:
    ```
  * **静默对抗边界**：主二进制中未静态硬编码具体 C2 域名/URL 与窃密目标路径，具体回连地址与二阶段载荷由运行期参数或关联投递链注入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增独立外部网页报告（本档案依据原始样本逆向档案与本地落盘实样归档静态提取整理）。
* **真实下载样本**：
  * `WindTape-Windshift`（`WindTape/lsd.app/Contents/MacOS/lsd`）| SHA-256：`7677fa6c8c0739ae3bdd53332df4f045e273dfe7a1fddbc32b4fefc4cad16ed3`（归档 `WindTape.zip` SHA-256：`19fdeeb20ceffead1f71b14af95f5ca0d64e23ac7587d3a40afb9d71b72435cc`）| 来源：`Objective-See` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WindTape-Windshift_7677fa6c8c07_WindTape.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WindTape-Windshift_7677fa6c8c0739ae.bin`
