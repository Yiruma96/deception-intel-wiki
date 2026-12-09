# [事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案

* **攻击类型**：macOS Gatekeeper 手动豁免诱导（User Override）· 无签名 DMG 内嵌动态 GIF 操作教程诱导右键打开 + Apple 开发者证书签名 `.mobileconfig` 配置描述文件社工投递
* **活跃时间与地区**：2020-06（Shlayer 先例）～ 2022-04-28 至 2022-07-25（3 个月内 Malwarebytes 检出 Chropex 2,156 次，研究发布于 2022-09-27）；关联本地实样捕获于 2026-01-16 · 全球个人与企业 macOS 终端
* **涉事软件与样本**：伪装载体与载荷：`Chropex`（无签名 macOS 广告软件 DMG 安装器）、`Shlayer`（伪造 `Flash Player` 安装器 `flashInstaller`）、`Zoom Updater`（红队测试载入 JXA 与 Apfell Objective-C 后渗透载荷）；描述文件载体：`profile.mobileconfig`（经 `/usr/bin/security cms -S -N` 使用 99 美元 Apple Developer ID Application 证书签名）；关联本地实样：`Start.dmg`（`macOS-DMG-Dropper` 家族，包名 `com.utils.installer`，应用名 `installer`，SHA-256 `013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9`，样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-DMG-Dropper_013c6bba0399_013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-DMG-Dropper_013c6bba039935c1.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者或红队人员构建钓鱼邮件或恶意软件托管网站，针对企业或个人 macOS 用户投递诱导下载链接，或诱导从 App Store 之外的网页下载假冒更新程序（如 `Flash Player`、`Zoom Updater` 或 `Chropex` 广告软件 DMG 映像）。
  2. 在描述文件投递路径中，攻击者先花费 99 美元注册 Apple Developer 账号获取 Developer ID 应用证书，在本地使用 `/usr/bin/security cms -S -N` 对自定义 XML 配置描述文件 `profile.mobileconfig` 进行签名，随后连同分步操作说明一并发送给目标用户。
  3. 浏览器或邮件下载的文件会被 macOS 写入隔离扩展属性（`com.apple.quarantine`）。在本地 2026-01-16 捕获的 `Start.dmg` 实样中，攻击者将镜像极限压缩至 `49,172` 字节，降低基于文件体积的常规过滤敏感度。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者或红队团队在钓鱼邮件借口（phishing email pretext）及恶意软件托管站点中，先诱使目标 macOS 用户点击链接下载假冒的应用程序安装包（如伪造的 `Flash Player` 安装器或 `Zoom Updater`），并预先给出后续的右键打开指引；针对 `.mobileconfig` 描述文件场景，则提供对应的分步安装操作说明引导用户双击导入。

#### 阶段 2：挂载映像与界面诱导绕过拦截

* **行为序列与强迫交互**：
  1. 用户双击打开下载的 `Chropex` 无签名 DMG 磁盘映像后，Finder 挂载窗口自动弹出；由于内部应用未经过 Apple Developer ID 签名与公证（Notarization），若用户按常规习惯直接双击图标，macOS Gatekeeper 会拦截执行并弹出无法验证开发者的阻断提示（仅提供移至废纸篓、取消或向 Apple 报告选项）。
  2. 为引导用户主动绕过 Gatekeeper，`Chropex` 恶意 DMG 直接在挂载窗口背景中内嵌一段循环播放的动态 GIF 演示动画，手把手演示如何对未签名应用图标执行“右键点击 → 选择打开（Open）”；`Shlayer` 等同类载荷则在挂载后的 DMG 窗口中直接展示图文安装说明，明确指示受害者先“右键点击”`flashInstaller` 并选择“打开”。
  3. 在 `Start.dmg` 实样中，卷内包含背景图（`has_bg_image=true`），其解包后的内部应用包通过 `Info.plist` 将自身标识为 `installer`（`CFBundleIdentifier=com.utils.installer`），以通用系统安装器身份降低用户戒备。
* **真实诱骗原话 / 界面文案**：

> **【DMG 安装向导页面指示原话（Shlayer 先例）】**
> * `"right-click"` on `flashInstaller` and select `Open`...（请先“右键点击”`flashInstaller` 并选择“打开”……）
>
> **【原文转述话术（Chropex 动态 GIF 与红队社工指引）】**
> * `Chropex` 磁盘映像（DMG）在挂载窗口中直接内嵌一段循环播放的动态 GIF，演示并引导目标用户使用右键点击（right-click）未签名图标并点击「Open（打开）」以触发 Gatekeeper 用户级手动豁免（User Override）。

#### 阶段 3：端内强迫交互与手动授权豁免

* **行为序列与强迫交互**：
  1. 用户依照 DMG 窗口内的动态 GIF 或安装向导文字提示，先取消初次双击弹出的阻断框，再**右键点击**（或按住 Control 键点击）未签名应用图标，并在右键下拉菜单中选择「Open（打开）」。
  2. macOS 随即弹出 Gatekeeper User Override 二次确认对话框，提供「Open（打开）」「Move to Trash（移至废纸篓）」「Cancel（取消）」三个按钮；在用户右键点击打开的瞬间，`syspolicyd` 守护进程会在系统日志中记录“因用户意图清除拦截面包屑（`Clearing breadcrumb URL due to intent:`）”的状态变更，并在用户点击「Open」后彻底豁免该应用的 Gatekeeper 拦截。
  3. 在签名 `.mobileconfig` 投递分支中，由于描述文件已携带有效的 Apple 开发者签名（消除未签名提示），用户双击 `profile.mobileconfig` 并按指引进入系统设置 `Settings > Profiles` 完成批准安装，从而使配置策略（如开启系统日志中的私有数据记录或下发恶意设备配置）生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方追加弹窗话术（本阶段交互由用户按阶段 2 指引在系统原生 Gatekeeper 确认框或 `Settings > Profiles` 面板中手动确认完成）。

#### 阶段 4：未公证载荷落地与命令执行

* **行为序列与强迫交互**：
  1. 一旦用户点击确认「Open」，未签名、未公证的恶意载荷即突破 File Quarantine 与 Gatekeeper 防线在用户终端上获得代码执行权限。
  2. 恶意载荷（或已通过早期自动化公证检测的 JXA 外壳应用）随后连接攻击者控制的 C2 服务器拉取并执行后渗透代码（如基于 Apfell 的 Objective-C 载荷）。在本地实样 `Start.dmg` 中，内层 Mach-O 二进制文件（支持 x86_64 与 arm64）仅依赖 Foundation 与 libobjc.A 框架并导入 `_system` API，用于执行 shell 命令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`syspolicyd` Gatekeeper 豁免日志与面包屑机制（来自 Medium 研究实验）**：
  * 守护进程 `/usr/libexec/syspolicyd` 维护 `/var/db/SystemPolicy` 中的 SQLite3 数据库。用户常规双击被拦截时，`syspolicyd` 添加“GateKeeper denial breadcrumb”；当用户右键点击并选择「Open」尝试手动覆盖时，在用户最终点下确认框按钮之前，日志即出现关键意图记录：
    ```text
    Clearing breadcrumb URL due to intent: /Users/antoniopiazza/Downloads/uhoh.app
    ```
  * 配合启用私有日志数据的 `.mobileconfig` 描述文件可通过 `log stream --predicate 'process == "syspolicyd"'` 捕获完整应用路径；签名描述文件时需规避 macOS `-Z`（哈希）参数缺陷，改用 `-N`（证书昵称）并将开发者证书置于钥匙串列表底部：
    ```bash
    /usr/bin/security cms -S -N "DeveloperID Application: Antonio Piazza (...)" -i /Path/to/unsigned/profile.mobileconfig -o /output/path/to/signed/profile.mobileconfig
    ```
* **自动化公证绕过对抗（JXA 远程加载分离）**：
  * 研究人员验证，当恶意应用本身仅包含运行 JXA（JavaScript for Automation）的轻量代码、而将 Apfell Objective-C 后渗透载荷保留在远端服务器时，提交 Apple 公证服务（Notary Service）可在数秒内通过自动化扫描并获得有效公证票据（直至约两周后证书被 Apple 吊销）。
* **本地归档实样 `Start.dmg` 静态结构实证（SHA-256：`013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9`）**：
  * **容器与体积**：`49,172` 字节（约 48 KB）UDIF/GPT 磁盘映像（含 Protective MBR 与 Primary GPT Header，zlib 压缩流特征 `78016360`），挂载卷带背景图（`has_bg_image=true`），解包后释放 `1,284,096` 字节内容，包含 3 个 Mach-O 文件与 `Info.plist` 元数据。
  * **伪装身份与签名缺失**：`Info.plist` 声明 `CFBundleIdentifier=com.utils.installer`、`CFBundleExecutable=installer`、`CFBundleName=installer`、`LSMinimumSystemVersion=10.15`、`LSUIElement=false`，`usage_descs` 与证书链（`certs`）均为空；内层 x86_64 与 arm64 Mach-O 二进制仅存在 ad-hoc 签名（`signing_id=com.utils.installer`，`entitlements` 为空），无 Apple Developer ID 签名及公证。
  * **极简执行面**：符号表仅含 `14~15` 个符号，依赖 `Foundation` 与 `libobjc.A`，唯一高敏导入 API 为 `_system`（通过 shell 执行命令；静态解包提取结果中外联 URL 与内联脚本均为空）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Jumping Over the Gate: Detecting Chropex Animated-GIF Gatekeeper User Override & Signed .mobileconfig Social Engineering - Medium](https://antman1p-30185.medium.com/jumping-over-the-gate-da555c075208)
* **真实下载样本**：
  * `Start.dmg`（`macOS-DMG-Dropper`）：SHA-256 `013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-DMG-Dropper_013c6bba0399_013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-DMG-Dropper_013c6bba039935c1.dmg`
