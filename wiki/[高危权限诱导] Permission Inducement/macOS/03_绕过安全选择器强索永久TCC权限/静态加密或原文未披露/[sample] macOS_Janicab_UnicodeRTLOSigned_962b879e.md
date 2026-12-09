# [sample] macOS_Janicab_UnicodeRTLOSigned_962b879e（OSX.Janicab 有效签名 Gladys Brady 间谍件：py2app 通用二进制与 RTLO 伪装文档诱导录屏录音）

* **攻击类型**：高危权限诱导 · macOS 滥用有效 Apple Developer ID 签名与 Unicode RTLO 伪装文档诱导运行并窃取屏幕/音频监控数据
* **活跃时间与地区**：F-Secure 最早披露、Objective-See 收录归档的经典 macOS 间谍件实样（具体首发日期、地区分布、感染量与涉案金额原文未披露）
* **涉事软件与样本**：
  * **伪装应用包与主载荷**：归档路径 `Janicab/RecentNews.?fdp.app/Contents/MacOS/installer`（据 F-Secure 报告利用 Unicode 右至左反转符 `U+202E` 将 `RecentNews.\u202efdp.app` 在 Finder 显示为 `RecentNews.ppa.pdf`；解包主载荷 `installer` 为 `108,432` 字节 `i386 + x86_64` Universal Fat Mach-O）
  * **Bundle 元数据**：`CFBundleIdentifier / signing_id = org.pythonmac.unspecified.installer`、`CFBundleName = installer`、`LSUIElement = None`
  * **签名证书链（本地字节实测有效）**：`Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Gladys Brady`（`entitlements=[]`）
  * **恶意家族**：`OSX.Janicab`
  * **样本哈希**：
    * 主载荷 `installer` SHA-256：`962b879e9c5c821a0f6ca1c1a0f66912bd7e03b99da177b3c3a85de140140f02`
    * 原始加密归档 `Janicab.zip` SHA-256：`48c7f0e3e3945ffed208276d99b6bafd57560d62c0a81289118e4c7ba7879d06`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Janicab_962b879e9c5c_Janicab.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Janicab_962b879e9c5c821a.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Unicode RTLO 文档伪装与有效证书穿透

* **行为序列与强迫交互**：
  1. 根据 F-Secure 公开报告与归档记录，攻击者在 `.app` 可执行包命名中嵌入 Unicode 右至左覆盖控制符（RTLO，`U+202E`），将 `RecentNews.\u202efdp.app` 视觉反转渲染为类似 PDF 文档的名称（`RecentNews.ppa.pdf`）并配以文档图标，诱使受害者误以为是“最新新闻 PDF 文档”而直接双击打开。
  2. 该应用持有真实的苹果开发者证书链 `Developer ID Application: Gladys Brady`，因此首次双击启动时能够直接通过 macOS Gatekeeper 校验而不会触发未签名拦截警告。
  3. 静态边界说明：本地解包提取的单个 `installer` Mach-O 二进制自身未包含 `U+202E` 文件名字节（该伪装位于外层 `.app` 目录名与 Bundle 包装层）。
* **真实诱骗原话 / 界面文案**：原文未披露本样本对话或弹窗诱骗原话（仅利用伪装文档名 `RecentNews.pdf` 诱导双击；下附同序列面向开发或系统授权引导的终端/安装器界面参照）。

![阶段 1 实景（同行为序列界面参照）：Jamf 披露的终端命令行与密码弹窗诱导安装界面参照（展示复制执行安装命令及弹出密码授权框的交互形态）](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：py2app 引导加载 Python 载荷

* **行为序列与强迫交互**：
  1. 受害者双击伪装文档后，实际启动 `Contents/MacOS/installer` 通用二进制。
  2. `installer` 内部调用 `py2app` 打包引导器符号（`_py2app_LSOpenFSRef`、`_py2app_CFURLCreateFromFileSystemRepresentation`、`_py2app_CFURLCreateWithFileSystemPath`），加载 Bundle 内的 Python 运行脚本（如 `__boot__.py`）并维持后台常驻隐身状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：屏幕录制、录音与辅助权限窃密监控

* **行为序列与强迫交互**：
  1. 据 F-Secure 报告及样本归档记录，恶意载荷启动后借助 Python 脚本与 `osascript` 等系统自动化原语，针对 macOS 终端实施屏幕截图、屏幕录制与麦克风音频录制。
  2. 在现代 macOS TCC 权限体系下，此类监控行为依赖绕过单窗选窗器诱导用户开启永久「Screen Recording（屏幕录制）」、「Microphone（麦克风）」及「Accessibility（辅助功能）」权限，从而获得后台静默截取全桌面画面的能力。
  3. 静态边界说明：本地单个 `installer` Mach-O 二进制的静态字符串中仅提取到 Apple CRL/OCSP 基础设施地址，未直接出现 `osascript` 或 `__boot__.py` 字符串（相关脚本位于 `.app` 包其余资源文件中）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（下附同行为序列 macOS TCC 屏幕录制/麦克风/辅助功能授权引导界面参照）。

![阶段 3 实景（同行为序列 TCC 授权界面参照）：macOS 应用权限引导面板（图示为 OBS Studio 的“Review App Permissions”弹窗参照，列出 Screen Recording、Camera、Microphone、Accessibility 四项权限跳转入口）](../../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 4：后台驻留与云服务 C2 批量回传

* **行为序列与强迫交互**：
  1. 载荷在后台隐身常驻并持续周期性采集桌面屏幕图像与音频片段，随后将采集数据打包上传至第三方云服务充当 C2 通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与签名链（本地字节实测）**：
  * 主载荷 `installer` 体积 `108,432` 字节，魔数 `cafebabe00000002`，包含 `i386` 与 `x86_64` 双架构（Universal Fat），符号表含 `233` 个符号，`frameworks` 与 `objc_classes`/`objc_methods` 均为空。
  * 代码签名链实测有效：`Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Gladys Brady`。
  * `signing_id = org.pythonmac.unspecified.installer`，`entitlements = []`（合法签名证书被滥用于签署间谍软件）。
* **py2app 引导符号与网络字符串**：
  * 符号表实测导入：` _py2app_LSOpenFSRef`、`_py2app_CFURLCreateFromFileSystemRepresentation`、`_py2app_CFURLCreateWithFileSystemPath`。
  * 二进制内部明文提取 URL 为 Apple 证书吊销与 OCSP 验证基础设施地址：`hxxp://crl[.]apple[.]com/root[.]crl`、`hxxp://ocsp[.]apple[.]com/ocsp-devid01`、`hxxps://www[.]apple[.]com/appleca/`。
* **静态边界声明**：
  * `installer` 单文件仅是 `py2app` 原生启动桩，实际承担录屏、录音及 `osascript` 调用的 Python 载荷以及 `U+202E` RTLO 命名伪装位于 `.app` 外部包目录结构与资源脚本中，未在当前解包单文件字节内直接呈现。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于 F-Secure/Objective-See 样本元数据与本地静态逆向重构的单包实证档案，未附外部权威网页报告 URL）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local`
  * 主载荷 SHA-256：`962b879e9c5c821a0f6ca1c1a0f66912bd7e03b99da177b3c3a85de140140f02`
  * 归档包 SHA-256：`48c7f0e3e3945ffed208276d99b6bafd57560d62c0a81289118e4c7ba7879d06`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Janicab_962b879e9c5c_Janicab.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Janicab_962b879e9c5c821a.bin`
  * 本地工作区实样与加密归档（Objective-See，密码 `infect3d`）：
    * [installer](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/962b879e9c5c821a/installer)
    * [Janicab.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Janicab.zip)
