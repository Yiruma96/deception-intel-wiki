# [sample] macOS_Minimalist_48KB_Start_DMG_Dropper_202601_013c6bba（48KB 极简微型 Start.dmg 加载器冒充系统 installer 绕过 Gatekeeper 实样）

* **攻击类型**：高危权限诱导 · 极简体积无公证 DMG 绕过 Gatekeeper 与系统安装器（`com.utils.installer`）身份伪装执行
* **活跃时间与地区**：首次捕获日期 2026-01-16 · 面向 macOS 桌面用户的跨区域分发样本（DMG 体积仅 49,172 字节 / 约 48 KB；具体受影响地区、发案数与涉案金额未在原始样本档案中披露）
* **涉事软件与样本**：
  * 原始交付文件名与家族：`Start.dmg`（隶属 `macOS-DMG-Dropper` 家族，档案编号 `MB-c064`，关联母事件 `Chropex` 无签名 DMG 绕过 Gatekeeper 投递链）
  * 伪装包标识与组件名：`CFBundleIdentifier = com.utils.installer`、`CFBundleName = installer`、`CFBundleExecutable = installer`（`LSMinimumSystemVersion = 10.15`，`LSUIElement = false`）
  * 签名与二进制形态：Ad-Hoc 本地临时签名（`signing_id = com.utils.installer`，无 Apple 开发者证书链、无公证票据、Entitlements 全空），内含 `x86_64` 与 `arm64` Mach-O
  * 样本哈希：DMG 主载荷 SHA-256 `013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9`；原始加密归档 ZIP SHA-256 `93d66f835da2e8dbd755fcdd439361194bb14556a7d938dc5804b65906921206`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-DMG-Dropper_013c6bba0399_013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-DMG-Dropper_013c6bba039935c1.dmg`；本地解包留存路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\013c6bba039935c1\Start.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：48 KB 极简 DMG 投递与挂载引导

* **行为序列与强迫交互**：
  1. 2026-01-16 捕获的 `Start.dmg` 全盘体积压缩至仅 49,172 字节（约 48 KB），显著低于正常 macOS 商用桌面应用动辄数十 MB 的体量，借极小体积与极少静态特征规避基于体积或富文本特征的过滤。
  2. 磁盘映像内含定制背景图（`has_bg_image=true`），在受害者双击挂载卷后呈现直观的图形引导（在同类安装诱导链路中，常配合网页端或挂载页指引运行名为安装器的组件并提示输入设备密码）。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列引导页面及安装器弹窗实景参照（非本样本静态直出字节）】**
> * 安装引导步骤文案（Jamf 披露同类终端/安装器引导实景）：`"Installation via Terminal command"`（通过终端命令安装）— `"1. Copy the installation command above. 2. Open the terminal on your device and paste the command, then press the "Return" button. 3. Enter your device password and confirm the installation."`（1. 复制上方安装命令；2. 在设备上打开终端并粘贴命令，随后按回车键；3. 输入您的设备密码并确认安装。）
> * 系统风格警告弹窗提示：`"Installer"` — `"Installer wants to make changes. Enter your password to allow this."`（Installer 想要进行更改。请输入密码以允许此操作。）

![阶段 1 实景（同行为序列安装引导与密码弹窗参照 · Jamf 披露的 Installer 诱导实景）：引导执行恶意安装指令并弹出名为 Installer 的密码授权请求框](../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：系统安装器身份伪装与 Gatekeeper 人工绕过

* **行为序列与强迫交互**：
  1. 解包后的应用程序包在 `Info.plist` 中将 `CFBundleIdentifier` 设为 `com.utils.installer`，`CFBundleExecutable` 与展示名均设为 `installer`，直接冒用通用系统安装器名称降低受害者对陌生执行体的警觉。
  2. 内层 Mach-O 仅包含无证书信任链的 Ad-Hoc 临时签名，无 Apple 官方公证；受害者在挂载卷内双击或遭遇拦截提示后，需按引导右键选择「打开」绕过 Gatekeeper。在同类高仿系统组件权限诱导链中，亦常出现冒充 `com.apple.*` 组件名的管理员密码确认框进一步索权。
* **真实诱骗原话 / 界面文案**：

> **【系统原生授权弹窗参照（同行为序列伪装系统组件参考，非本样本静态直出字节）】**
> * 伪装系统服务变更请求（Objective-See 同序列实景参照）：`"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。请输入密码以允许此操作。）

![阶段 2 实景（同行为序列系统组件提权弹窗参照 · Objective-See 披露的授权框）：冒充系统服务或安装器组件名诱导输入本地管理员密码](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：极简 Foundation 外壳触发与 `_system` 命令执行

* **行为序列与强迫交互**：
  1. 用户预期启动常规图形安装器，实际触发的却是一个仅包含 14–15 个符号的极简 Foundation 程序（链接 `Foundation` 与 `libobjc.A`），没有任何真实业务安装向导逻辑。
  2. 该程序唯一导入的系统执行原语为 `_system`，可直接经由 Shell 执行内联命令；在归档同族行为模式中，此类伪装系统马甲的加载器常先等待或延迟执行以躲避沙箱与人工实时观察，并在后续环节进一步诱导授予「辅助功能（Accessibility）」等高危控制权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术（样本静态解包 `urls` 与 `scripts` 均为空）。

![阶段 3 实景（同行为序列核心目标权限参照 · Security & Privacy → Accessibility 面板）：同类系统马甲与加载器在取得执行立足点后进一步诱导开启辅助功能以跨窗口操控与防撤权](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：二阶段载荷拉取与静态边界

* **行为序列与强迫交互**：
  1. 在档案归因的组合行为链中，此类微型 Dropper 通过 `_system` 调用 Shell 拉取在线二阶段远控或窃密载荷并建立驻留。
  2. 需要说明的是，本样本本地静态解包未发现明文 Shell 命令正文、外联 URL 或 `LaunchAgents` 脚本，且 `Info.plist` 中 `LSUIElement` 为 `false`（未显式声明 Dock 隐藏），其真实二阶段投递地址与运行期延迟触发逻辑需通过动态沙箱执行取证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简容器与分区结构**：
  * 本地留存 `Start.dmg` 实测大小 `49,172` 字节，SHA-256 为 `013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9`。
  * 镜像头 `magic=78016360`（zlib level-1 压缩流），采用 Protective MBR + Primary GPT Header 分区结构，成功解包释放约 `1,284,096` 字节内容，包含安装背景图（`has_bg_image=true`）与 3 个 Mach-O 文件。
* **`Info.plist` 与内层 Mach-O 静态特征**：
  * `Info.plist` 实测字段：`CFBundleIdentifier = com.utils.installer`、`CFBundleName = installer`、`CFBundleExecutable = installer`、`LSMinimumSystemVersion = 10.15`、`LSUIElement = false`、`usage_descs` 为空；`beh_hits` 仅包含标准 DTD 声明 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`。
  * 内层 `x86_64` 与 `arm64` Mach-O 仅含 `Ad-Hoc` 签名（`code_sig.signed=true`，`signing_id=com.utils.installer`），`certs` 与 `entitlements` 均为空。
  * 导入表与符号极度精简：仅链接 `Foundation` 与 `libobjc.A`，总符号数 `sym_count = 14~15`，唯一导入执行 API 为 `api_symbols=["_system"]`。
* **静态边界诚实说明**：
  * 本地字节直接证实了 48 KB 极限压缩体积、`com.utils.installer` 身份冒充、Ad-Hoc 无证书签名以及唯一导入 `_system` API；但具体传递给 `_system` 的 Shell 命令字符串、二阶段下载 URL 及持久化位置均未在静态明文中暴露。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附独立外部网页报告链接（本篇依据 MalwareBazaar 样本归档元数据与本地实样静态逆向整理；关联父级事件为 `[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案`）。
* **真实下载样本**：
  * 来源池：`local_malwarebazaar_mac`（原始交付文件名 `Start.dmg`，档案编号 `MB-c064`，首次捕获 `2026-01-16`）
  * 完整 SHA-256（DMG 主载荷）：`013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9`
  * 原始加密归档 ZIP SHA-256：`93d66f835da2e8dbd755fcdd439361194bb14556a7d938dc5804b65906921206`
  * 本地 `样本总库_All_Samples` 路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-DMG-Dropper_013c6bba0399_013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-DMG-Dropper_013c6bba039935c1.dmg`
  * 本地辅助留存路径：
    * [Start.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/013c6bba039935c1/Start.dmg)
    * [013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip)
