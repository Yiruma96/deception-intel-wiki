# [sample] OSX.CreativeUpdate 伪装 Firefox 升级镜像与 Qt5 自绘 mdworker 隐身矿工木马（81c01f02 / M1B-03）

* **攻击类型**：密码框诱导 · 伪造软件更新镜像投递、系统进程名冒充与跨平台自绘容器对抗（Trojanized Browser Update / System Process Masquerade）
* **活跃时间与地区**：源自 Objective-See `blog_0x29`（Patrick Wardle 披露的 OSX.CreativeUpdate 下载站劫持事件）· 本地归档分析于 2026-12-06 ~ 2026-12-07 · 原始归档外包 `CreativeUpdate.zip` 体积 67,117,622 字节（68 成员），内层实测主样本 `81c01f02_1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip` 体积 4,469,040 字节（未披露具体感染规模）
* **涉事软件与样本**：
  * 伪装镜像与进程名：`Firefox 58.0.2.dmg`（`bundle_name="MozillaFirefox"`、`bundle_id="org.mozilla.firefox"`、`LSUIElement=true`）、`mdworker`（冒充 macOS 系统 Spotlight 索引守护进程）
  * 签名证书与身份：`code_sig.signing_id = 'mdworker'`（非 ad-hoc），证书 `'Developer ID Application: Ramos Jaxson (C3TQC53LLK)'`
  * 恶意家族：`CreativeUpdate`（`OSX.CreativeUpdate`）
  * 外联矿池域名：`hxxps://minergate[.]com`
  * 样本 SHA-256：主实测载荷 `81c01f0257bf52eb25764a5cd86ff6b1eeee3c401d5278dc3dd2478e121e2d2e`（内层归档成员 `CreativeUpdate/mdworker.zip` 为 3,575,948 字节，SHA-256 `f10dbe68153292426fa5d0598c210da1ab97d1f34e62e28cd5bb1c1d18011019`）
  * 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/CreativeUpdate_81c01f0257bf_CreativeUpdate.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/CreativeUpdate_81c01f0257bf52eb.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：下载站劫持与伪造 Firefox 升级镜像投递

* **行为序列与强迫交互**：
  1. 攻击者通过供应链/下载站劫持向 macOS 用户投递嵌套压缩包 `CreativeUpdate.zip`，内含伪装为浏览器官方升级镜像的 `Firefox 58.0.2.dmg` 以及命名为 `mdworker.zip` / `1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip` 的后续载荷，包内同时混杂 `__MACOSX` 与 `.DS_Store` 目录结构干扰静态分析。
  2. 诱饵镜像直接盗用 Mozilla 官方标识（`CFBundleIdentifier="org.mozilla.firefox"`、`bundle_name="MozillaFirefox"`），但在 `Info.plist` 中反常地设置 **`LSUIElement=true`** 以隐藏 Dock 图标并实现后台静默驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗下载页原话（实测样本字节的 `high_value_strings` 亦为空）。

![阶段 1 实景（同品牌 Firefox DMG 升级镜像伪装参照）：macOS 桌面 Firefox 磁盘镜像安装窗口，展示“Firefox Browser”字样、火狐图标拖拽至 Applications 文件夹引导及桌面 dmg 文件](../../../../assets/samples/macos/ref_lab_objsee_firefox_dmg_lure.png)

#### 阶段 2：真 Developer ID 签名绕过 Gatekeeper 与系统进程名冒充

* **行为序列与强迫交互**：
  1. 解压释放的 `mdworker` 主可执行体及随包 `QtCore.framework` 等动态库（Qt 5 自绘框架）持有有效的 Apple 开发者签名证书 **`Developer ID Application: Ramos Jaxson (C3TQC53LLK)`**（非 ad-hoc 签名），借此绕过 macOS Gatekeeper 的首次启动拦截。
  2. 其 `code_sig.signing_id` 被刻意设置为 **`mdworker`**，在进程列表与执行层面冒充位于 `/System/Library/` 下的系统 Spotlight 索引核心守护进程，混淆安全工具与用户排查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Qt 5 跨平台自绘框架模态交互与控件树文本盲区对抗

* **行为序列与强迫交互**：
  1. 主程序并非使用 macOS 原生 AppKit 控件构建界面，而是完整捆绑了 Qt 5 动态框架（`Frameworks/QtCore.framework/Versions/5/QtCore`、`QtNetwork.framework`、`QtSql.framework`、`QtWebSockets.framework` 等）。由于界面元素由 Qt 跨平台框架自绘，依赖 macOS 原生 Accessibility / UTG 控件树采集的检测机制无法读取窗口文本，形成典型原生控件树文本盲区。
  2. 按 Objective-See `M1B-03` 档案对该类行为序列的归类，此类假更新器常在安装初始化或组件校验前弹出仿冒系统授权的模态密码框（如以浏览器更新/安全组件修复名义请求管理员密码）；需注意，在本地落盘样本 `81c01f02` 的静态字节扫描中并未提取到明文弹窗提示语（若存在 UI 文案则内嵌于编译期 Qt 资源），而静态符号表实证坐实的核心载荷为 MinerGate 挖矿客户端。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（档案行为序列参考）】**
> * Objective-See `M1B-03` 档案及同序列 macOS 假更新器归类记载其常以更新器需管理员认证或安全组件修复名义诱导输入密码；本地实测样本 `81c01f02` 静态字节未读出明文弹窗字符串。

![阶段 3 实景（同行为序列 macOS 假管理员密码模态框参照）：灰色系统样式弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”及 Password 输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：MinerGate 代理探测、矿池外连持久化与假报错退场掩护

* **行为序列与强迫交互**：
  1. 静态逆向符号表显示，载荷中的 MinerGate 矿工组件通过 Qt 网络栈调用 `QNetworkProxyFactory::systemProxyForQuery` 与 `MinerGate::NetworkEnvironment::getSystemProxy` 查询系统代理配置，绕过 AppKit/NSTask 常规网络调用特征直接联网。
  2. 随后样本以 `mdworker` 身份长期驻留后台并连接 `hxxps://minergate[.]com` 矿池；在同行为序列的桌面端假更新窃密/驻留变体中，恶意软件常在后台完成落地或外传后故意弹出“兼容性错误/缺失组件”报错提示假装无法运行，以打消受害者疑虑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（下图为同序列 macOS 伪装更新/窃密程序常见“兼容性错误”掩护报错界面参照）。

![阶段 4 实景（同行为序列 macOS 假兼容性错误掩护页参照）：白底窗口提示点击顶栏按钮继续，声称文件因兼容性问题无法打开或缺少组件，按快捷键启动 Compatibility Wizard 可自动修复](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **双层嵌套归档与体积差异核验**：
  * 原归档记录外层 `CreativeUpdate.zip` 体积 67,117,622 字节（68 个成员），包含 `CreativeUpdate/Firefox 58.0.2.dmg`（`bundle_name="MozillaFirefox"`、`bundle_id="org.mozilla.firefox"`、`LSUIElement=true`）以及 `1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip!/mdworker/Frameworks/`（捆绑无签名 `QtCore.framework` 6.25 MB、`QtNetwork.framework` 1.52 MB、`QtSql.framework`、`QtWebSockets.framework`）。
  * 本地磁盘实测抽出的主样本 `81c01f02_1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip` 实测 4,469,040 字节（SHA-256 `81c01f0257bf52eb25764a5cd86ff6b1eeee3c401d5278dc3dd2478e121e2d2e`），解包记录含 3 个成员：`CreativeUpdate/1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip`、`CreativeUpdate/Firefox 58.0.2.dmg`、`CreativeUpdate/mdworker.zip`（3,575,948 字节，SHA-256 `f10dbe68153292426fa5d0598c210da1ab97d1f34e62e28cd5bb1c1d18011019`），并包含 `__MACOSX` 与 `.DS_Store` 干扰层。
* **Mach-O 符号表、Qt 运行时与签名铁证**：
  * 运行时框架：`Qt`（随包 `mdworker/Frameworks/QtCore.framework/Versions/5/QtCore`）。
  * 代码签名与证书：`code_sig.signing_id = 'mdworker'`（非 ad-hoc），证书为 `'Developer ID Application: Ramos Jaxson (C3TQC53LLK)'`。
  * 关键 C++ 修饰符号（MinerGate 经 Qt 网络栈探测系统代理）：
    * `__ZN20QNetworkProxyFactory19systemProxyForQueryERK18QNetworkProxyQuery`
    * `__ZN9MinerGate18NetworkEnvironment14getSystemProxyEv`
  * 硬编码外联目标：`hxxps://minergate[.]com`（注：纯静态字节扫描下未见明文 `high_value_strings` 弹窗口令文案，恶意核心实证为伪装更新器植入 MinerGate 挖矿组件）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇源自 Objective-See `blog_0x29` 披露案例（Patrick Wardle，样本档案 `M1B-03`）及本地落盘样本深度静态逆向，未附原始外部网页 URL。
* **真实下载样本**：
  * 完整 SHA-256：`81c01f0257bf52eb25764a5cd86ff6b1eeee3c401d5278dc3dd2478e121e2d2e`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/CreativeUpdate_81c01f0257bf_CreativeUpdate.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/CreativeUpdate_81c01f0257bf52eb.zip`（原归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CreativeUpdate.zip` 与 `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\objectivesee_cre\inner_extracted\81c01f02_1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip`）
