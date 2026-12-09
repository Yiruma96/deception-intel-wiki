# [sample] macOS_MB_FakeWSJ_WallStreetJournal_DMG_ab631968（仿华尔街日报 WSJ macOS 磁盘映像实样：179 KB 轻量容器借财经媒体品牌标识诱导侧载挂载与命令执行）

* **攻击类型**：高危权限诱导 · macOS Gatekeeper 侧载绕过与品牌仿冒恶意容器投递（假冒桌面客户端 DMG 磁盘映像）
* **活跃时间与地区**：未披露具体在野投放起止时间与受害地域分布（样本收录于 MalwareBazaar macOS 样本库，关联同系列搜索广告投毒与假软件挂载诱导活动；2026-12-07 完成本地离线二进制解包核验）
* **涉事软件与样本**：
  * **伪装应用与标识**：`WSJ.app`（`WSJ.dmg`，仿冒财经媒体《华尔街日报》Wall Street Journal 桌面端；`CFBundleIdentifier`：`com.utils.WSJ`；`CFBundleName` / `CFBundleExecutable`：`WSJ`；`LSMinimumSystemVersion`：`10.15`；`LSUIElement`：`false`）
  * **所属恶意家族**：`FakeWSJ-Stealer-DMG`
  * **代码签名与架构**：Ad-Hoc 临时签名（`signing_id`：`com.utils.WSJ`，证书链为空，无 Apple Developer ID 签名与官方公证）；内含 3 个 Mach-O 二进制载荷（`x86_64` ×2、`arm64` ×1）
  * **样本哈希与体积**：DMG 实样 SHA-256 `ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae`（压缩体积 `179,197` 字节，解包后 `1,398,784` 字节）；原始加密归档 SHA-256 `58f1699e092f768b12aff277c2aaad219babedfb9802d5675a2f8981eb1e29fc`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeWSJ-Stealer-DMG_ab6319681e94_ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeWSJ-Stealer-DMG_ab6319681e94ab31.dmg`
    * 本地解包与归档备份：`诱骗类调研wiki/corpus/samples/unpacked/ab6319681e94ab31/ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg`、`无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：品牌仿冒包装与外部投递挂载

* **行为序列与强迫交互**：
  1. 攻击者通过自动化容器打包流水线生成体积仅 `179,197` 字节的轻量级磁盘映像 `WSJ.dmg`，以知名财经媒体《华尔街日报》（Wall Street Journal）缩写 `WSJ` 作为品牌伪装，降低金融、投资等受众的戒心。
  2. 受害者经外部渠道获取 `WSJ.dmg` 并双击挂载后，Finder 呈现常规应用图标与标准安装容器形态（本样本静态解包确认 `has_bg_image=false`、`scripts=[]`、`dmg_strings=[]`），引导用户将 `WSJ.app` 拖入应用程序目录或直接双击启动。
  3. 在同类 macOS 侧载与终端安装诱导序列中，部分投递落地页还会配合伪装安装向导或终端命令引导页面，诱导用户执行辅助命令并输入本机密码。
* **真实诱骗原话 / 界面文案**：本样本静态解包未包含独立安装引导脚本、背景大图文字或弹窗文本（`scripts`、`dmg_strings` 及 `verbatim_dialogs` 均为空，仅依托 `WSJ` 应用名与 `com.utils.WSJ` 包标识实施品牌仿冒）。在同行为序列真实参照页面中，可见如下伪装终端安装引导文案：

> **【同行为序列参照界面文案（非本 SHA-256 静态提取）】**
> * `"Installation via Terminal command"`（通过终端命令安装）
> * `"1. Copy the installation command above."`（1. 复制上方的安装命令。）
> * `"2. Open the terminal on your device and paste the command, then press the "Return" button."`（2. 打开设备上的终端并粘贴命令，然后按“Return”键。）
> * `"3. Enter your device password and confirm the installation."`（3. 输入您的设备密码并确认安装。）

![阶段 1 实景（同行为序列真实参照）：构建工程与终端命令安装诱导界面，深色终端窗口上叠加黄色警告三角弹窗并诱导复制粘贴命令及输入设备密码](../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：触发系统 Gatekeeper 未公证侧载阻断

* **行为序列与强迫交互**：
  1. 由于 `WSJ.app` 仅带有 Ad-Hoc 临时签名（`signing_id=com.utils.WSJ`，证书链为空），未通过 Apple Developer ID 签名及官方公证，首次在 macOS 上直接双击运行时会触发 Gatekeeper 安全拦截机制。
  2. 系统弹出默认阻断告警框，提示 Apple 无法验证该应用是否包含恶意软件，并默认提供「完成（Done）」或蓝色高亮的「移到废纸篓（Move to Trash）」按钮阻止其执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方额外话术（系统原生阻断弹窗由 macOS Gatekeeper 触发，非施害方伪造界面）。

![阶段 2 实景（同行为序列官方系统参照）：macOS Gatekeeper 弹出未公证应用阻断告警框，提示无法验证应用安全性并提供 Done 与 Move to Trash 选项](../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

#### 阶段 3：诱导手动放行绕过安全校验

* **行为序列与强迫交互**：
  1. 为绕过 Gatekeeper 拦截，此类型未公证 DMG 攻击链通常依托引导指令或安装向导提示受害者采用「右键点击 → 打开」，或前往「系统设置 → 隐私与安全性（Privacy & Security）」面板。
  2. 受害者在「安全性（Security）」栏找到被阻止的应用提示后，手动点击「仍要打开（Open Anyway）」并确认放行，从而人工解除系统对未公证二进制的首道执行限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本静态未见自定义绕过指引文本，依赖同序列常见的右键打开或系统设置「仍要打开」操作完成放行）。

![阶段 3 实景（同行为序列官方系统参照）：macOS 系统设置「隐私与安全性」面板，显示被阻止应用提示及“仍要打开（Open Anyway）”手动放行按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 4：启动内层载荷与 Shell 通道拉起

* **行为序列与强迫交互**：
  1. 放行运行 `WSJ.app` 后，主程序执行内层 Mach-O 二进制（含 `x86_64` 与 `arm64` 架构）。
  2. 本地逆向核验显示内层 3 个 Mach-O 仅显式导入 `_system` API，通过 `system()` 调用底层 Shell 命令通道。在同家族（`FakeWSJ` / `Poseidon` 关联投放链）行为中，该通道用于进一步拉起 `osascript` 仿冒密码弹窗、调用 `security` 访问钥匙串或收集浏览器会话与凭据，但本样本静态载荷中未见明文 URL、域名或密码框对话字符串，具体二阶段命令需在动态运行期观测确认。
* **真实诱骗原话 / 界面文案**：本样本内层二进制未见明文弹窗句子、脚本或外连地址，原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与 `Info.plist` 元数据实证**：
  * 原始磁盘映像 `ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg` 大小为 `179,197` 字节，解包后体积为 `1,398,784` 字节。
  * 解包所得 `Info.plist` 关键键值：`CFBundleIdentifier` = `com.utils.WSJ`，`CFBundleName` = `WSJ`，`CFBundleExecutable` = `WSJ`，`LSMinimumSystemVersion` = `10.15`，`LSUIElement` = `false`，`usage_descs` 为空。
  * DMG 容器无背景图（`has_bg_image=false`）、无内置脚本（`scripts=[]`）、无明文容器字符串（`dmg_strings=[]`）。
* **内层 Mach-O 签名与符号导入特征**：
  * 镜像内含 3 个 Mach-O 二进制（`x86_64` ×2、`arm64` ×1），均呈 `adhoc` 签名状态（`signing_id=com.utils.WSJ`，`certs=[]`）。
  * 动态链接框架为 `Foundation` 与 `libobjc.A`。
  * 静态导入表极简，唯一显式导入的高危系统调用为 `_system`，作为 Shell 命令执行通道将真实恶意指令延迟至运行期展开，从而降低静态字符面暴露度（解包提取结果中 `scripts`、`urls`、`certs` 均为空）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为本地 MalwareBazaar 样本独立逆向归档；关联主题事件见 `[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（macOS 本地验证样本库）
  * 完整 SHA-256：`ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae`（加密归档 SHA-256：`58f1699e092f768b12aff277c2aaad219babedfb9802d5675a2f8981eb1e29fc`）
  * 本地样本总库归档路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeWSJ-Stealer-DMG_ab6319681e94_ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeWSJ-Stealer-DMG_ab6319681e94ab31.dmg`
