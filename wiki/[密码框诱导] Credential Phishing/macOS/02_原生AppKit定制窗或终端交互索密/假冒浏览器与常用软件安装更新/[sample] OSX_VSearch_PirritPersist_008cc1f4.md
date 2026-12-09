# [sample] OSX_VSearch_PirritPersist_008cc1f4（macOS VSearch/Pirrit 守护载荷持久化与浏览器搜索流量劫持案）

* **攻击类型**：macOS 高危权限诱导 · 假冒浏览器组件/影音工具安装器提权、LaunchDaemon 持久化与浏览器扩展/搜索流量劫持（`OSX.VSearch` / Pirrit 家族）
* **活跃时间与地区**：2026-12-06 收录归档（Objective-See 在野样本库） · 面向 macOS 桌面端用户的跨区搜索推广与下载站点分发
* **涉事软件与样本**：
  * **恶意家族**：`OSX.VSearch`（Pirrit 广告软件/流量劫持家族）
  * **核心载荷**：`VSearch (Pirrit)/VSearch`（100,872 字节，x86_64 Mach-O，魔数 `0xcffaedfe`，无代码签名与公证，SHA-256：`008cc1f4dcd6db615f7cdf02039aefcff60913e057bbbaeb0fed75a39440f912`）
  * **原始归档包**：`VSearch (Pirrit).zip`（39,404 字节，含 2 项文件，归档 SHA-256：`d9d068f4916782b1f4c4389038bc9f03f047cef24bc01670e87f5e5fc08a5980`）
  * **系统伪装命名**：`com[.]apple[.]*` 前缀 LaunchDaemons 守护进程、`Library/LaunchAgents` 启动项
  * **跟踪回传域名与端点**：`hxxp://t[.]trkitok[.]com/track/slog?mid=`、`hxxp://t[.]trkitok[.]com/track/surl?mid=`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.VSearch_008cc1f4dcd6_VSearch (Pirrit).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.VSearch_008cc1f4dcd6db61.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（搜索推广与假冒浏览器组件/安装向导投递）

* **行为序列与强迫交互**：
  1. 攻击者通过搜索引擎推广、网页弹窗或捆绑下载站投递 `VSearch (Pirrit).zip` 诱导包；同类 VSearch/Pirrit 分发链常在乱码网页或影音播放页弹出伪造的浏览器缺失字体/Flash 更新或搜索助手安装向导，诱导用户下载安装。
  2. 需要说明的实证边界：上述网页诱导界面与假安装器交互发生在核心守护载荷之外的前置分发环节，解包后的 `VSearch` 二进制本身不包含前端弹窗或安装向导 UI 代码。
* **真实诱骗原话 / 界面文案**：核心守护二进制静态字节中未内置前置下载页文案；同序列前置浏览器组件/字体缺失弹窗参照文案如下：

> **【假冒浏览器系统字体缺失弹窗文案（同序列参照）】**
> * `"System font required"`（需要系统字体）
> * `"Some interface elements cannot be displayed correctly because the required system font is missing."`（由于缺少必需的系统字体，部分界面元素无法正确显示。）
> * `"Recommended font package: Segoe UI / Roboto"`（推荐字体包：Segoe UI / Roboto）
> * `"Skip"` / `"Download font"`（跳过 / 下载字体）
> * `"You can continue without installing the font, but text rendering may look broken or unreadable."`（您可以不安装该字体继续，但文本渲染可能会显示异常或无法阅读。）

![阶段 1 实景（同序列参照原图）：Chrome 乱码网页上弹出 System font required 白色弹窗，谎称缺少必需系统字体并推荐安装，含 Skip 与蓝色 Download font 按钮](../../../../assets/samples/macos/ref_lab_chrome_font_required_lure.png)

#### 阶段 2：诱导安装与管理员提权

* **行为序列与强迫交互**：
  1. 用户运行前置捆绑安装器后，攻击链在安装阶段诱导用户完成系统授权并输入管理员密码（如借助高仿 `com.apple.*` 系统组件命名的授权框请求更改系统配置），从而使无签名的 `VSearch` 载荷得以向系统级目录 `/Library/LaunchDaemons` 写入配置。
  2. 载荷本体在获得写入时机并落地后，全程不创建应用主窗口或 Dock 图标，无 `NSAlert` 弹窗，以静默后台方式运行。
* **真实诱骗原话 / 界面文案**：`VSearch` 守护载荷内部不含系统密码弹窗调用串；同序列冒充苹果系统服务名的提权授权弹窗参照如下：

> **【冒充系统服务管理员授权弹窗文案（同序列参照）】**
> * `"com.apple.audio.driver2 wants to make changes."`（com.apple.audio.driver2 想要进行更改。）
> * `"Enter your password to allow this."`（输入您的密码以允许此操作。）
> * `"User Name:"` / `"Password:"` / `"Cancel"` / `"OK"`（用户名 / 密码 / 取消 / 好）

![阶段 2 实景（同序列参照原图）：macOS 系统授权弹窗中以 com.apple.audio.driver2 系统前缀命名请求变更并索要管理员密码](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：系统辅助功能权限参照与后台静默驻留

* **行为序列与强迫交互**：
  1. `VSearch` 守护载荷落地后调用 `_system` / `_popen` 执行 `launchctl unload -F`，先强制卸载同名既有服务再重新加载，将自身注册至 `/Library/LaunchDaemons`（使用 `com[.]apple[.]` 前缀伪装系统服务）及 `/Library/LaunchAgents`，混入系统进程列表以规避用户排查。
  2. 在更广泛的 macOS 权限诱导序列中，攻击者亦常进一步诱导用户解锁「Security & Privacy → Privacy → Accessibility」，勾选伪装的 `com.apple.*` 项以获取跨窗口控制权并防止撤权（注：本 `008cc1f4` 二进制静态符号中未见 TCC 辅助功能直接申请字符串）。
* **真实诱骗原话 / 界面文案**：核心守护载荷运行时保持零界面驻留；同序列「Security & Privacy → Accessibility」授权页参照如下：

> **【系统设置辅助功能权限页文案（同序列参照）】**
> * `"Allow the apps below to control your computer."`（允许下面的应用控制您的电脑。）
> * `"com.apple.audio.driver"`
> * `"Click the lock to make changes."`（点按锁按钮以进行更改。）

![阶段 3 实景（同序列参照原图）：macOS 系统设置 Security & Privacy 的 Privacy 页选中 Accessibility，列表内勾选了伪装为 com.apple.audio.driver 的条目](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：浏览器扩展篡改、数据读取与流量变现

* **行为序列与强迫交互**：
  1. 驻留后的 `VSearch` 守护进程访问用户各主流浏览器配置与数据目录，包括 Safari 扩展目录（`/Library/Safari/Extensions`）、Chrome 用户数据与同步备份目录（`Google/Chrome/Default/Web Data`、`Google/Chrome/Default/Sync Data Backup/`）以及 Firefox 配置目录（`Application Support/Firefox/`）。
  2. 载荷内含扩展清理指令片段 `; rm -R *[.]safariextension`，用于清理冲突的 Safari 扩展并静默安装/篡改浏览器扩展，最终导致受害者浏览器默认搜索与主页被劫持。
  3. 后台通过硬编码的跟踪端点 `hxxp://t[.]trkitok[.]com/track/slog?mid=` 与 `hxxp://t[.]trkitok[.]com/track/surl?mid=` 持续回传搜索日志与 URL 访问轨迹，完成广告流量劫持与变现。（注：本地实测字节仅见上述跟踪信标 URL，未见独立的二阶段脚本下载 URL。）
* **真实诱骗原话 / 界面文案**：本阶段全程在后台静默读写浏览器扩展与配置数据库，无前端弹窗文案。

---

### 真实样本静态逆向与代码对抗特征

* **二进制基础属性（实测核验）**：
  * 核心载荷 `VSearch` 为 100,872 字节的无签名 `x86_64` Mach-O 可执行文件（魔数 `0xcffaedfe`，代码签名证书 `certs` 字段为空，无公证信息）。
  * Objective-C 类列表（`objc_classes`）与弹窗列表为空，静态层不存在 `NSAlert` 或 `osascript` 等本地交互弹窗构造逻辑。
* **系统持久化与进程伪装字符串 / API**：
  * 导入系统命令执行符号：`_popen`、`_system`。
  * 硬编码服务管理与伪装路径字符串：
    * `launchctl unload -F`
    * `/Library/LaunchDaemons` 与 `Library/LaunchDaemons/com[.]apple[.]` 前缀伪装路径
    * `/Library/LaunchAgents`
* **浏览器数据劫持与清理指令片段**：
  * `/Library/Safari/Extensions`
  * `; rm -R *[.]safariextension`
  * `Google/Chrome/Default/Web Data`
  * `Google/Chrome/Default/Sync Data Backup/`
  * `Application Support/Firefox/`
* **硬编码跟踪回传端点**：
  * `hxxp://t[.]trkitok[.]com/track/slog?mid=`
  * `hxxp://t[.]trkitok[.]com/track/surl?mid=`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地实测在野样本逆向与取证档案，无外部网页报告链接。
* **真实下载样本**：
  * SHA-256（核心载荷）：`008cc1f4dcd6db615f7cdf02039aefcff60913e057bbbaeb0fed75a39440f912`
  * SHA-256（原始归档包）：`d9d068f4916782b1f4c4389038bc9f03f047cef24bc01670e87f5e5fc08a5980`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.VSearch_008cc1f4dcd6_VSearch (Pirrit).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.VSearch_008cc1f4dcd6db61.bin`
