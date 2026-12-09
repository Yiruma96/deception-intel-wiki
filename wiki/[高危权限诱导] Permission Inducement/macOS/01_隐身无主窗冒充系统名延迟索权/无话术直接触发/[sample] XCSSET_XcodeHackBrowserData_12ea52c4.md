# [sample] XCSSET 寄生 Xcode 工程供应链的多层混淆 AppleScript 窃密载荷逆向样本分析（5a212c5c）

* **攻击类型**：macOS 开发者供应链感染 / TCC 权限继承与静默窃密脚本投递（基于 Xcode 工程寄生与嵌套混淆 AppleScript）
* **活跃时间与地区**：收录于 Objective-See 在野恶意样本归档（`ObjectiveSee_Archive`） · 面向 macOS 开发者群体 · 归档包 `XCSSET.zip` 体积 `7,653,579` 字节，内含 `18` 个成员（涵盖 `XCSSET/A/` 与 `XCSSET/B/` 双代模块，核心脚本载荷 `b.sh` 体积 `47,504` 字节，同包另有同类模块 `jey.sh` `36,488` 字节）
* **涉事软件与样本**：恶意家族 `XCSSET` · 寄生目标 `Xcode` 工程构建链（归档内并置 `XCSSET/A/Xcode.app/Contents/Resources/Scripts/main.scpt`、`XCSSET/B/b.sh`、`XCSSET/B/jey.sh` 与开源浏览器数据导出工具 `XCSSET/B/HackBrowserData`） · 主载荷 `b.sh` 为纯文本 Shell/AppleScript 混合脚本（无签名、无明文外联 URL） · 主载荷 SHA-256 `5a212c5ce1e0f41e721ce0940afb381b694a2e32a6d19c1d2210f703636362df`（归档包 `XCSSET.zip` SHA-256 `68359cf878364d6f372d6e9cc302f546491abe992ed3ef60e61b5a39ec27f97b`，同包 `jey.sh` SHA-256 前缀 `0fbd0e19`） · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/XCSSET_5a212c5ce1e0_XCSSET.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/XCSSET_5a212c5ce1e0f41e.sh`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工程投递与构建期寄生触发

* **行为序列与强迫交互**：
  1. 攻击者以受篡改的 `Xcode` 工程供应链或伪装组件包形式向 macOS 开发者投递 `XCSSET.zip`（内含 `A/Xcode.app/Contents/Resources/Scripts/main.scpt` 与 `B/b.sh`、`B/jey.sh`、`B/HackBrowserData` 共 18 个成员）。
  2. 当受害者在本地打开或构建相关工程/脚本上下文时，构建流程或宿主脚本自动调用 `osascript` 执行 `47,504` 字节的外层脚本 `b.sh`（不弹出独立安装向导窗口，以静默后台方式衔接开发构建动作）。
* **真实诱骗原话 / 界面文案**：原文未披露独立前端诱骗弹窗或网页话术（该样本无独立弹窗界面，依托开发者工程构建上下文静默触发）。

#### 阶段 2：多层 Base64 内存解混淆与宿主权限继承

* **行为序列与强迫交互**：
  1. `b.sh` 外层采用 `try` 语句包裹 `do shell script "osascript -e ..."` 结构，核心参数为 `$(echo Vm0weGQx... | base64 -D)` 形式的嵌套编码载荷。
  2. 脚本在运行期经由管道连续执行 **8 层 `base64 -D` 解码**，在内存中还原出 `4,735` 字节的明文 AppleScript 模块（内部声明 `set moduleName to "nlly"`）。
  3. 由于脚本直接派生自已受用户信任的宿主进程上下文（如 Xcode 或终端会话），可继承宿主已获得的 macOS TCC 受保护目录（Desktop、Documents、Downloads 或应用配置目录）访问权，从而规避针对未知进程单独弹出系统文件选择器或 TCC 授权框引发开发者警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（该阶段通过借用已授权宿主权限绕过面向用户的独立授权提示）。

![阶段 2 实景（macOS TCC 权限参照）：macOS 系统针对受保护目录发起的 TCC 文件夹访问授权弹窗（图中以 TextMate 为例展示「"TextMate" would like to access files in your Desktop folder.」及 Don't Allow / Allow 按钮；XCSSET 通过寄生 Xcode 等已授权宿主上下文继承此类 TCC 目录访问权限）](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 3：主机环境指纹采集与隐私数据暂存

* **行为序列与强迫交互**：
  1. 解密后的 `nlly` 模块定义全局变量 `DOT_KEEP`、`moduleName`、`serialNumber`、`userName`、`tempFolder` 与 `domain`，随即调用内置 `do shell script` 采集主机硬件与系统状态信息。
  2. 采集动作包括读取硬件平台序列号（`ioreg -k IOPlatformSerialNumber`）、检查 LaunchServices 安全偏好配置（`plutil -p ~/Library/Preferences/com.apple.LaunchServices/com.apple.launchservices.secure.plist`）以及探测系统完整性保护开启状态（`csrutil status`），并将收集结果与目标目录数据归集至 `tempFolder` 暂存。
  3. 归档包 `XCSSET/B/` 目录同时并置开源多浏览器数据导出工具 `HackBrowserData`，用于针对浏览器凭据、Cookie 与历史数据实施配套收集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远端外传、二阶段下发与痕迹清理

* **行为序列与强迫交互**：
  1. 采集与打包完成后，脚本将 `tempFolder` 中的数据外传至模块配置的 `domain`（远端 C2 响应与二阶段下发模块依赖线上服务端，处于离线静态分析边界之外）。
  2. 执行收尾阶段依据变量 `DOT_KEEP` 控制本地暂存文件与痕迹的保留或清理策略，降低开发者事后排查感知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 2 实景（报告原图）：微软安全报告中展示的 XCSSET 早期版本第四阶段 boot() 模块调度逻辑示意图，新版在此基础上增加了 Firefox 检测并扩展了 LaunchDaemon 与剪贴板劫持模块](../../../../assets/report_screenshots/p1_perm/www-microsoft-com-8f32a38762_69fb539e.png)

### 真实样本静态逆向与代码对抗特征

* **归档布局与实测成员**：
  * `XCSSET.zip`（SHA-256：`68359cf878364d6f372d6e9cc302f546491abe992ed3ef60e61b5a39ec27f97b`，`7,653,579` 字节）共含 `18` 项成员，核心包括 `XCSSET/B/b.sh`（`47,504` 字节，SHA-256：`5a212c5ce1e0f41e721ce0940afb381b694a2e32a6d19c1d2210f703636362df`）、同类脚本 `XCSSET/B/jey.sh`（`36,488` 字节，SHA-256 前缀 `0fbd0e19`）、`XCSSET/B/HackBrowserData` 以及 `XCSSET/A/Xcode.app/Contents/Resources/Scripts/main.scpt`。
* **8 层嵌套 Base64 解混淆实证**：
  * `b.sh` 外层脚本以 `try` + `do shell script` 调用 `osascript -e` 执行 `$(echo Vm0weGQx...` 编码块，纯文本中无明文 URL 与签名证书。
  * 对 `47,504` 字节样本执行连续 8 层 Base64 静态解码后，可 100% 还原出 `4,735` 字节明文 AppleScript 源码，关键声明与命令片段如下：

```applescript
set moduleName to "nlly"
global serialNumber
global userName
global tempFolder
global domain
global DOT_KEEP

do shell script "(ioreg -k IOPlatformSerialNumber | grep IOPlatformSerialNumber | cut -w -f5 | xargs) 2>/dev/null || true"
do shell script "(plutil -p ~/Library/Preferences/com[.]apple[.]LaunchServices/com[.]apple[.]launchservices[.]secure[.]plist | grep ..."
do shell script "csrutil status | grep -q enabled && echo 1 || echo 0"
```

* **静态分析边界说明**：`b.sh` 的 8 层 Base64 载荷已完整静态还原为明文 AppleScript；但远端二阶段下发脚本及实际 `domain` 控制端响应需联网动态获取，处于离线静态边界之外；同归档内的 `HackBrowserData` 与 `main.scpt` 二进制架构、Plist 属性及 Safari 相关漏洞利用未在本次单脚本字节核验中展开。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本档案基于 Objective-See 本地归档样本实测逆向整理）。
* **真实下载样本**：
  * 主载荷 `b.sh` SHA-256：`5a212c5ce1e0f41e721ce0940afb381b694a2e32a6d19c1d2210f703636362df`
  * 归档包 `XCSSET.zip` SHA-256：`68359cf878364d6f372d6e9cc302f546491abe992ed3ef60e61b5a39ec27f97b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/XCSSET_5a212c5ce1e0_XCSSET.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/XCSSET_5a212c5ce1e0f41e.sh`
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] XCSSET新版在临时目录伪造System Settings应用守株待兔弹窗骗取root权限.md`）：`0fbd0e1995472f308cf1ac8229a02c277035404426769fa50947a72c95ad7d31`、`12ea52c4089d100e679a2350f03e598b2f3feebfbbd2ed5631a2a7a20b07e826`、`f3bc158619b2aad17def966f0ac8dddc2107e4911a7c488d358d906f27ac2a2b`
* [Microsoft Security Blog: Analyzing the Latest Updates to XCSSET](https://www.microsoft.com/en-us/security/blog/2025/09/25/xcsset-evolves-again-analyzing-the-latest-updates-to-xcssets-inventory)
