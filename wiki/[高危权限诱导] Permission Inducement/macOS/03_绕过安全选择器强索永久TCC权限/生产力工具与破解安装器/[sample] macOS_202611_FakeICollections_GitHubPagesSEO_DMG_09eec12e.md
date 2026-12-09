# [sample] macOS 2026-11 仿冒桌面整理软件 iCollections_9.7.2.dmg 镜像背景图文拆解 Gatekeeper 侧载实样（09eec12e7b01）

* **攻击类型**：高危权限诱导 · macOS 仿冒商业软件 DMG 投递 + 镜像背景分步图文诱导手动绕过 Gatekeeper 拦截与 Finder 自动化授权
* **活跃时间与地区**：2026-11-03 捕获（MalwareBazaar 在野实样，文件名 `iCollections_9.7.2.dmg`，情报关联标签 `icollections-github-io`） · 地区与具体感染量原样本档案未披露
* **涉事软件与样本**：伪装商业桌面整理软件 `iCollections` · Bundle ID `com.utils.icollections` · 可执行文件 `iCollections`（`LSMinimumSystemVersion=11.5`，`LSUIElement=false`） · 样本家族 `macOS-GitHubPages-FakeApp-DMG` · 镜像体积 `657,767` 字节（zlib 压缩 UDIF HFS 镜像，解压后载荷约 `24,117,248` 字节 / HFS 镜像 `33,554,432` 字节，内含 `3` 个 Mach-O 二进制） · Entitlements 含 `com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only`、`com.apple.testmanagerd` · SHA-256 `09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-GitHubPages-FakeApp-DMG_09eec12e7b01_09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-GitHubPages-FakeApp-DMG_09eec12e7b01dd16.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒商业桌面软件分发与 DMG 挂载背景图文诱导

* **行为序列与强迫交互**：
  1. 样本伪装为知名 macOS 桌面整理商业软件 `iCollections`（投递文件名为 `iCollections_9.7.2.dmg`，压缩后仅 `657,767` 字节；在情报归档中关联 `icollections-github-io` 仿冒下载分发）。
  2. 受害者下载并双击挂载 `iCollections_9.7.2.dmg` 后，Finder 挂载窗口内嵌一张定制引导背景大图（`has_bg_image=true`），将整个“绕过系统安全拦截 + 放行应用控制 Finder”的操作拆解为 `Step 1`、`Step 2`、`Step 3` 三个图文步骤，并配以加粗红色框线标注目标按钮及向右下方的 `Right click →` 箭头指引。
* **真实诱骗原话 / 界面文案（直接提取自本样本 DMG 内嵌背景图）**：

> **【DMG 挂载窗口背景大图图文指引（`Step 1` – `Step 3`）】**
> * `Step 1`：`"Right-click the application icon and select Open. You will see a security warning. Click “OK”"`（右键点击应用图标并选择“打开”。您将看到一条安全警告，请点击“OK”。）
> * `Step 2`：`"Right-click the application icon again and select Open once more. Click “Open”"`（再次右键点击应用图标并再一次选择“打开”。点击“Open”。）
> * `Step 3`：`"Confirm that you want to install the application. Click “Allow”"`（确认您要安装该应用，点击“Allow”。）
> * 底部方向提示：`"Right click →"`（右键点击 →）

![阶段 1 实景（本样本 DMG 实提背景图）：09eec12e7b01 内置 Step 1–Step 3 图文教程，直接教唆受害者通过两次右键 Open 绕过未公证警告并点击 Allow 授权控制 Finder](../../../../assets/samples/macos/09eec12e7b01_dmg_background.png)

#### 阶段 2：诱导用户手动拆解 Gatekeeper 未公证拦截并放行系统弹窗

* **行为序列与强迫交互**：
  1. 由于伪装应用包（`com.utils.icollections`）未经 Apple 商店或有效公证流程签名，首次运行将触发 macOS Gatekeeper 拦截弹窗（提示 `"iCollections" can't be opened because Apple cannot check it for malicious software.`），或在新版 macOS 中于「系统设置 › 隐私与安全性」拦截并显示“仍要打开（Open Anyway）”选项。
  2. 受害者按 DMG 背景图 `Step 1` 与 `Step 2` 的指引，先点击警告框中的 `OK`，随后再次右键选择 `Open` 并点击系统二次确认框中的 `Open` 按钮，亲手越过 Gatekeeper 防护，使恶意 Mach-O 二进制得以启动执行。
* **真实诱骗原话 / 界面文案**：本阶段 DMG 背景图直接复用了 macOS 系统警告框截图作为操作示范（系统弹框原文如下，实际诱导文字见阶段 1 背景图步骤说明）：

> **【背景图所附引导示范弹窗文案】**
> * `""iCollections" can't be opened because Apple cannot check it for malicious software."`（无法打开“iCollections”，因为 Apple 无法检查其是否包含恶意软件。）

![阶段 2 实景（macOS 官方「隐私与安全性」面板放行参照）：在新版 macOS 中，未公证应用被 Gatekeeper 拦截后需引导用户进入系统设置点击 Open Anyway 人工放行](../../../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：诱导授予 Finder 自动化控制（AppleEvents）与文件操作执行

* **行为序列与强迫交互**：
  1. 完成 Gatekeeper 放行后，DMG 背景图 `Step 3` 继续预先引导受害者放行随后的系统自动化授权框：当系统弹出 `"iCollections" want to access to control Finder.` 请求时，背景图将其包装为“确认安装应用”，红框标注要求用户点击 `Allow`。
  2. 样本内层 `x86_64` Mach-O 导入了 `std::__fs::filesystem` 的 `__copy_file`、`__remove_all`、`__create_directory`、`recursive_directory_iterator` 等文件系统操作接口，并携带 `temporary-exception.files.absolute-path.read-only`、`get-task-allow` 与 `testmanagerd` 等例外/调试权限声明；在获得 Finder 控制权与用户交互放行后，可执行本地文件遍历、复制与清理操作。
  3. 静态分析边界说明：本 DMG 镜像内 `dmg.scripts=[]`（无外置壳脚本），其静态字节及 `Info.plist` 中未包含明文远端 C2 URL、网络连接域名、`CFBundleShortVersionString` 或假密码框弹窗字符串，安装启动后的网络回传与后续窃密行为需在动态沙箱执行后进一步观测。
* **真实诱骗原话 / 界面文案**：

> **【DMG 背景图 `Step 3` 引导授权的系统框示范文案】**
> * `""iCollections" want to access to control Finder. Allowing control will provide access to documents and data in Finder, and to perform actions within that app."`（“iCollections”想要访问以控制 Finder。允许控制将提供对 Finder 中文档和数据的访问权限，并可在该应用内执行操作。）

---

### 真实样本静态逆向与代码对抗特征

* **UDIF DMG 封装与应用元数据**：
  * 原始下载样本为 `657,767` 字节 zlib 压缩 UDIF 镜像（文件头魔数 `789cedda314e0241`），解包后数据体 `24,117,248` 字节（挂载 HFS 镜像映射 `33,554,432` 字节），包含 `3` 个 Mach-O 文件与定制安装背景图（`has_bg_image=true`），无 DMG 安装脚本（`dmg.scripts=[]`）。
  * `Info.plist` 关键键值：`CFBundleIdentifier = com.utils.icollections`、`CFBundleName = iCollections`、`CFBundleExecutable = iCollections`、`LSMinimumSystemVersion = 11.5`、`LSUIElement = false`、`usage_descs = {}`。
* **异常 Entitlements 与重打包特征**：
  * 二进制携带非正规商业软件常规配置的调试与例外权限声明：`com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only`、`com.apple.testmanagerd`。
* **内层 Mach-O 符号锚点**：
  * 内层 `x86_64` Mach-O 包含 `18` 个 load commands（`ncmds=18`）与 `281` 个符号（`sym_count=281`），导入 `std::__fs::filesystem::__copy_file`、`__remove_all`、`__create_directory` 与 `recursive_directory_iterator`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附公开外部研究网页链接（源自 2026-11-03 MalwareBazaar 在野捕获实样逆向归档）。
* **真实下载样本**：
  * SHA-256：`09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-GitHubPages-FakeApp-DMG_09eec12e7b01_09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-GitHubPages-FakeApp-DMG_09eec12e7b01dd16.dmg`
