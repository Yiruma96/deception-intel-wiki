# [sample] OSX_Wirenet_FakeFinderKeylog_41dfab4a（macOS Wirenet 伪装 Finder.app 登录项持久化与 Firefox 凭据及击键窃取案）

* **攻击类型**：macOS 高危权限诱导 · 跨平台后门冒充系统 `Finder.app`、登录项持久化、全局输入监控/截屏与浏览器凭据窃密（`OSX.Wirenet` / `NetWeirdRC` 家族）
* **活跃时间与地区**：2026-12-06 收录归档（Objective-See 在野样本库） · 针对 macOS 终端用户的伪装系统应用与假更新分发
* **涉事软件与样本**：
  * **恶意家族**：`OSX.Wirenet`（`NetWeirdRC`）
  * **主载荷**：`Wirenet (NetWeirdRC)/Wirenet`（78,140 字节，Mach-O，魔数 `0xcefaedfe`，无代码签名与 entitlements，SHA-256：`41dfab4ade85a7ea2df6f726ea711b60ddac7aa29d77a6bc5654564dec46cef7`）
  * **伪装载体**：`A/Finder.app/Contents/MacOS/Finder`（63,768 字节，Mach-O，魔数 `0xcefaedfe`，无签名，冒用系统 `Finder` 应用名称及蓝色笑脸图标）
  * **原始归档包**：`Wirenet (NetWeirdRC).zip`（68,447 字节，含 5 项文件，归档 SHA-256：`716dc64ee1b1101f715ead7b22f74c97975b081c9b6f95426fd4abd424a2a7a3`）
  * **高危能力与权限接口**：登录项（Login Items）/ `LaunchAgents` 持久化、`sqlite3` 读取 Firefox 凭据、`_CGDisplayCreateImage` 屏幕抓取、`_CGEventPost` / `_CGEventTap` 键盘事件捕获（输入监听 Input Monitoring / 辅助功能）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Wirenet_41dfab4ade85_Wirenet (NetWeirdRC).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Wirenet_41dfab4ade85a7ea.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（假冒软件/浏览器组件诱导与系统应用包伪装投递）

* **行为序列与强迫交互**：
  1. 攻击者通过网络下载或假冒浏览器核心组件/系统升级提示（同序列惯用诱饵）投递 `Wirenet (NetWeirdRC).zip` 归档包。
  2. 归档包内部包含主后门二进制 `Wirenet` 与伪装应用包 `Finder.app`（复用系统文件管理器 `Finder` 名称与蓝色笑脸图标，可执行文件亦命名为 `Finder`），借用户对系统自带组件的信任降低防备、避免被排查卸载。
* **真实诱骗原话 / 界面文案**：本地解压后的两个 Mach-O 二进制自身不携带前端下载网页文案；同序列假冒浏览器组件/系统字体缺失诱导弹窗参照如下：

> **【假冒浏览器系统字体缺失弹窗文案（同序列参照）】**
> * `"System font required"`（需要系统字体）
> * `"Some interface elements cannot be displayed correctly because the required system font is missing."`（由于缺少必需的系统字体，部分界面元素无法正确显示。）
> * `"Recommended font package: Segoe UI / Roboto"`（推荐字体包：Segoe UI / Roboto）
> * `"Skip"` / `"Download font"`（跳过 / 下载字体）
> * `"You can continue without installing the font, but text rendering may look broken or unreadable."`（您可以不安装该字体继续，但文本渲染可能会显示异常或无法阅读。）

![阶段 1 实景（同序列参照原图）：Chrome 乱码网页上弹出 System font required 白色弹窗，谎称缺少必需系统字体并推荐下载安装包](../../../../assets/samples/macos/ref_lab_chrome_font_required_lure.png)

#### 阶段 2：静默驻留与进程马甲伪装

* **行为序列与强迫交互**：
  1. 载荷启动后刻意保持“零界面”隐身状态：静态分析显示 Objective-C 界面类（`objc_classes`）为空，不弹窗口、不在 Dock 显示图标。
  2. 程序调用 `_CFURLCreateFromFileSystemRepresentation` 与 `_CFURLGetFileSystemRepresentation` 解析自身路径完成自定位，以 `Finder` 进程名常驻后台混入活动监视器进程列表；同时 `Finder` 载荷内置 `LaunchAgents` plist 路径模板与 `/bin/bash` 调用串，并调用 `_LSSharedFileListCreate`、`_kLSSharedFileListSessionLoginItems`、`_LSSharedFileListInsertItemURL` 将自身写入系统登录项（Login Items）实现开机自启，利用 `_LSSharedFileListItemRemove` 清除异常项以防撤权。
* **真实诱骗原话 / 界面文案**：本阶段以系统组件马甲静默驻留为主，无前端文字弹窗。

#### 阶段 3：全局输入监听 / 辅助功能权限前提

* **行为序列与强迫交互**：
  1. 后门载荷在符号层面导入了 `_CGEventPost` / `_CGEventTap` 与 `_CGDisplayCreateImage` 等图形与事件接口，但在 macOS 权限体系下，跨应用全局键盘监听与屏幕抓取需要用户开启「隐私与安全性 → 输入监听（Input Monitoring）」或「辅助功能（Accessibility）」权限放行。
  2. 需要说明的实证边界：本地二进制字节与 `Finder` 伪装体中未直接包含诱导用户开启 TCC 权限的弹窗提示文本；实际攻击流程中需由前置安装向导或系统权限引导页诱导用户在系统设置内打开相应开关（见下述官方系统设置参照页）。
* **真实诱骗原话 / 界面文案**：载荷静态字节无内置 TCC 诱导弹窗文案；macOS「输入监听」系统设置页与引导参照如下：

> **【macOS 系统设置输入监听页引导文案（同序列官方界面参照）】**
> * `"Input Monitoring"`（输入监听）
> * `"Allow the applications below to monitor input from your keyboard even while using other applications."`（允许下面的应用在使用其他应用时监听来自您键盘的输入。）
> * `"Allow applications to monitor keyboard input"`（允许应用监听键盘输入）

![阶段 3 实景（同序列参照原图）：macOS 系统设置 Input Monitoring 页，红框与箭头标注引导用户开启列表中对应服务的键盘监听开关](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 4：浏览器凭据直读、击键捕获与外传

* **行为序列与强迫交互**：
  1. 主载荷 `Wirenet` 通过 `_dlopen` 动态加载 `sqlite3[.]dylib`，调用 `sqlite3_open`、`sqlite3_prepare_v2`、`sqlite3_step`、`sqlite3_column_text` 直接读取用户目录下 `%s/Library/Application Support/Firefox` 与 `%s/Library/Mozilla/Firefox` 中的 SQLite 凭据数据库。
  2. 同时具备调用 `/bin/sh` 执行 shell 命令及通过 `_CGDisplayCreateImage` 抓屏、`_CGEventPost` / `_CGEventTap` 捕获击键的能力；窃取的凭据与键盘输入数据经由外传模块回传（C2 地址经编译期加密处理，静态未暴露明文外部 C2 URL，仅见格式串 `hxxp://www[.]google[.]com` 与 `hxxp://%s%s`）。
* **真实诱骗原话 / 界面文案**：本阶段为后台静默窃密与外传，无交互文案。

---

### 真实样本静态逆向与代码对抗特征

* **双二进制解包结构（实测核验）**：
  * 主载荷 `Wirenet`：78,140 字节，Mach-O（魔数 `0xcefaedfe`），无代码签名、无 `entitlements`。
  * 伪装载体 `A/Finder.app/Contents/MacOS/Finder`：63,768 字节，Mach-O（魔数 `0xcefaedfe`），无代码签名。
* **系统应用冒名与持久化字符串 / 符号**：
  * `Finder` 载荷明文包含 `>CFBundleName<`、`%s/Library/LaunchAgents/%s[.]plist`、`/bin/bash`。
  * 自定位与登录项持久化 API 符号：`_CFURLCreateFromFileSystemRepresentation`、`_CFURLGetFileSystemRepresentation`、`_LSSharedFileListCreate`、`_kLSSharedFileListSessionLoginItems`、`_LSSharedFileListInsertItemURL`、`_LSSharedFileListItemRemove`。
* **Firefox SQLite 凭据窃取与命令执行特征**：
  * 字符串：`%s/Library/Application Support/Firefox`、`%s/Library/Mozilla/Firefox`、`Application Support/Firefox`、`/bin/sh`、`sqlite3[.]dylib`、`sqlite3_open`、`sqlite3_prepare_v2`、`sqlite3_column_text`。
  * 动态链接调用与格式串：`_dlopen`、`hxxp://www[.]google[.]com`、`hxxp://%s%s`。
* **屏幕与键盘捕获符号**：
  * `_CGDisplayCreateImage`（屏幕抓取）
  * `_CGEventPost` / `_CGEventTap`（事件注入与键盘截获；注：部分独立审计记录提示 `CGEventTap` 仅见于符号表/历史分析对照，基础字符串清单未见明文 API 名）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地实测在野样本逆向与取证档案，无外部网页报告链接。
* **真实下载样本**：
  * SHA-256（主载荷 `Wirenet`）：`41dfab4ade85a7ea2df6f726ea711b60ddac7aa29d77a6bc5654564dec46cef7`
  * SHA-256（原始归档包）：`716dc64ee1b1101f715ead7b22f74c97975b081c9b6f95426fd4abd424a2a7a3`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Wirenet_41dfab4ade85_Wirenet (NetWeirdRC).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Wirenet_41dfab4ade85a7ea.bin`
