# [sample] macOS_MacInstaller_FakeSoftwareDMG_6e22a1d9（MacInstaller 伪造通用 Mac 安装器 DMG 实样：431 KB 签名双包容器借 MDM 命名与隐藏下载器实施隐蔽拉起）

* **攻击类型**：高危权限诱导 · macOS 伪造通用软件安装器与隐藏后台下载器（Developer ID 签名伪装 + 系统马甲 + AppleScript 提权执行）
* **活跃时间与地区**：未披露具体首发活跃时间与受害地域分布（样本收录于 Objective-See macOS 恶意样本库；2026-12-07 完成本地离线 DMG 解包与证书核验）
* **涉事软件与样本**：
  * **伪装安装器与内部双 Bundle**：`MacInstaller.dmg`（归档内路径 `MacInstaller/MacInstaller.dmg`）；解包内含双应用 Bundle：`mdm.macLauncher`（可执行文件 `macLauncher`，`LSUIElement=false`）与 `osxdl.Downloader`（隐藏无界面下载器，`LSUIElement=true`）；内部行为串关联 `Downloader.app` 与 `ZIGGY_MA.APP`
  * **所属恶意家族**：`MacInstaller`
  * **代码签名证书**：检出两张 `Developer ID Application` 签名证书——`Developer ID Application: Walt Yark (B9452892K5)`（为 `mdm.macLauncher` 签名，`signed=true`，`entitlements` 为空）与 `May Cohen (389QLFJ9GP)`
  * **样本哈希与体积**：DMG 实样 SHA-256 `6e22a1d9f931ac1c026f5ac953d88e84f507a9ca51dfd089f4f2539ce4369cb8`（压缩体积 `430,917` 字节，解压体积 `1,333,248` 字节）；原始加密归档 SHA-256 `3a3679b5426254839432512bd23d1dfda1cbd66590d46b747b0b0052c34488fc`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacInstaller_6e22a1d9f931_MacInstaller.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacInstaller_6e22a1d9f931ac1c.dmg`
    * 本地解包与归档备份：`诱骗类调研wiki/corpus/samples/unpacked/6e22a1d9f931ac1c/MacInstaller.dmg`、`无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacInstaller.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通用软件安装器伪装投递与 Finder 挂载引导

* **行为序列与强迫交互**：
  1. 攻击者以中性的 `MacInstaller.dmg` 命名适配各类搜索下载跳转落地页或伪造软件下载按钮，将恶意载荷体积压低至 `430,917` 字节（约 431 KB），采用“小壳后置下发”策略降低静态特征密度。
  2. 受害者下载并挂载 `MacInstaller.dmg` 后，Finder 打开包含定制背景图（`has_bg_image=true`）的图形化安装窗口，展示 `macLauncher` 应用图标并引导用户双击或拖拽至应用程序目录启动安装（DMG 容器内无独立安装脚本 `scripts=[]`）。
  3. 凭借外层 `mdm.macLauncher` 的 `Developer ID Application: Walt Yark (B9452892K5)` 合法样式开发者签名，应用得以顺畅绕过默认的无签名 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：本样本 DMG 背景大图的具体图文与按钮文字在静态字节层未直接解出（无明文 UI 字符串）。在同行为序列真实参照场景中，伪装安装器亦常通过终端命令或安装向导引导用户输入设备密码确认安装：

> **【同行为序列参照界面文案（非本 SHA-256 静态提取）】**
> * `"Installation via Terminal command"`（通过终端命令安装）
> * `"1. Copy the installation command above."`（1. 复制上方的安装命令。）
> * `"2. Open the terminal on your device and paste the command, then press the "Return" button."`（2. 打开设备上的终端并粘贴命令，然后按“Return”键。）
> * `"3. Enter your device password and confirm the installation."`（3. 输入您的设备密码并确认安装。）

![阶段 1 实景（同行为序列真实参照）：伪造安装程序在终端或向导页面诱导受害者执行命令并输入设备密码完成安装](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：MDM 系统马甲掩护与隐藏后台下载器潜伏

* **行为序列与强迫交互**：
  1. 主引导程序刻意使用 `mdm.macLauncher` 作为 Bundle ID，以 `mdm.` 前缀冒充移动设备管理（MDM）或系统管理组件建立权威信任感。
  2. 同包内嵌的第二个应用 `osxdl.Downloader` 将 `LSUIElement` 设为 `true`，使其在运行期间不显示 Dock 图标与常规主窗口，从而在后台静默潜伏，等待触发或延迟拉起下一阶段动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：调用 AppleScript 自动化并诱导系统变更与辅助功能授权

* **行为序列与强迫交互**：
  1. `macLauncher` 内层 Mach-O 显式导入 `_OBJC_CLASS_$_NSAppleScript` 并调用 `executeAndReturnError:` 方法执行 AppleScript 脚本；在同家族授权与提权链路中，此类执行通道常配合 `do shell script` 触发系统管理员授权对话框，冒充系统组件索取管理员密码。
  2. 获取高权限或结合后续交互后，同序列载荷常进一步引导用户在「Security & Privacy → Privacy → Accessibility（辅助功能）」中授予恶意进程控制电脑的权限，以便借助 AppleEvents 自动化操控界面或维持驻留。
* **真实诱骗原话 / 界面文案**：本样本静态字节层未提取出具体的 AppleScript 脚本正文或自定义弹窗原文。在同行为序列真实参照界面中，可见冒充 `com.apple.*` 系统服务弹出管理员密码授权框的伪装文案：

> **【同行为序列参照界面文案（非本 SHA-256 静态提取）】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。请输入您的密码以允许此操作。）

![阶段 3 实景（同行为序列真实参照）：冒充系统驱动或管理组件名称弹出 macOS 授权框诱导输入管理员密码](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同行为序列真实参照）：macOS「Security & Privacy → Accessibility」面板，列表勾选伪装进程授权其控制电脑](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：隐藏下载器拉取后续载荷（静态证据边界说明）

* **行为序列与强迫交互**：
  1. 根据双 Bundle 结构及同族行为特征，隐藏下载器 `osxdl.Downloader`（`LSUIElement=true`）与行为串关联的 `Downloader.app`、`ZIGGY_MA.APP` 负责在后台向远端请求并下发下一阶段载荷（如广告软件或浏览器劫持组件）。
  2. 需要明确界定静态证据边界：本地字节核验未在当前 DMG 解包结果中发现真实的恶意 C2 下载 URL 或已落盘的二阶段安装包（静态提取到的 URL 仅含 `chart.googleapis`、`clang.llvm.org` 等开发库文档地址），下游广告木马安装链属于同族下载器行为参照。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器与双 Bundle 结构实证**：
  * `MacInstaller.dmg` 压缩体积 `430,917` 字节，解压体积 `1,333,248` 字节（解包状态正常，`has_bg_image=true`，`scripts=[]`）。
  * 内含两个独立应用 Bundle（`macho_count=2`）：
    * 主启动器：`CFBundleIdentifier` = `mdm.macLauncher`，`CFBundleExecutable` = `macLauncher`，`LSUIElement=false`（以前台可见安装器形态出现并利用 `mdm.` 命名伪装系统管理组件）。
    * 隐藏下载器：`CFBundleIdentifier` = `osxdl.Downloader`，`LSUIElement=true`（隐藏 Dock 图标与主界面）。
* **开发者证书签名实证（修正早先无签名误判）**：
  * 解包证书链检出两张 `Developer ID Application` 证书：`Developer ID Application: Walt Yark (B9452892K5)` 与 `May Cohen (389QLFJ9GP)`。
  * 内层 `mdm.macLauncher` Mach-O 确认由 `Developer ID Application: Walt Yark (B9452892K5)` 签名（`signed=true`，`signing_id=mdm.macLauncher`，`entitlements` 为空）。
* **API 符号与行为字符串锚点**：
  * 导入关键 Objective-C 类与方法：`_OBJC_CLASS_$_NSAppleScript` 与 `executeAndReturnError:`，用于运行期动态执行 AppleScript。
  * 提取行为字符串命中：`Downloader.app`、`ZIGGY_MA.APP`、`NSAppleScript` 以及沙盒读写权限条目 `com.apple.app-sandbox.read-write`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为本地 Objective-See 样本库独立逆向归档；关联主题事件见 `[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案`）。
* **真实下载样本**：
  * 来源池：`Objective-See`（macOS 本地恶意样本库）
  * 完整 SHA-256：`6e22a1d9f931ac1c026f5ac953d88e84f507a9ca51dfd089f4f2539ce4369cb8`（加密归档 SHA-256：`3a3679b5426254839432512bd23d1dfda1cbd66590d46b747b0b0052c34488fc`）
  * 本地样本总库归档路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacInstaller_6e22a1d9f931_MacInstaller.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacInstaller_6e22a1d9f931ac1c.dmg`
