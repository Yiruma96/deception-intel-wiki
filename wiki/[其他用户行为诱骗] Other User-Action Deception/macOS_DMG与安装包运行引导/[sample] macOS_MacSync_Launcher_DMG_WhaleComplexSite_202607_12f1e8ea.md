# [sample] macOS MacSync Launcher.dmg（12f1e8ea）：极简 GPT 镜像与通用启动器绕过 Gatekeeper 延迟拉起窃密链实样剖析

* **攻击类型**：高危权限诱导 · macOS 极简通用命名启动器 DMG 侧载绕过 Gatekeeper 与二阶段延迟载荷拉起
* **活跃时间与地区**：首次捕获日期 `2026-07-26`（2026 年 7–9 月 `MacSync` 跨月演进早期实样）· 全球范围（macOS 桌面端，MalwareBazaar 关联投递标签 `whale-complex-site`）；单包体积 `117,984` 字节（约 `115 KB`，解压后 `1,353,728` 字节），未披露具体感染总规模。
* **涉事软件与样本**：
  * **恶意家族**：`MacSync`
  * **投递载体与伪装应用**：`Launcher.dmg`（`117,984` 字节）、内含 `Launcher.app` / `www.app` 通用占位启动器（`CFBundleIdentifier = com.utils.Launcher`，`CFBundleName = Launcher`，`CFBundleExecutable = Launcher`）
  * **签名状态**：Ad-hoc 自签名（`signed=true`，`adhoc=true`，`signing_id=com.utils.Launcher`，`certs=[]`，无 Apple Developer ID 商业开发者证书及公证）
  * **关联投递标签**：`whale-complex-site`
  * **实样 SHA-256**：`12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900`（归档包 SHA-256：`9da4943ab7bdf1ec86a390bdd005d500d9d719f08f60d51b6b7bce3674c51307`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacSync_12f1e8ea44fa_12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacSync_12f1e8ea44fae73b.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页端投递与中性通用启动器伪装

* **行为序列与强迫交互**：
  1. 关联站点（MalwareBazaar 标注为 `whale-complex-site`）向 macOS 用户下发仅 `115 KB` 级的极简 GPT 磁盘映像 `Launcher.dmg`。
  2. 镜像内不冒充任何知名商业品牌，也未嵌入自定义引导背景图（`has_bg_image=false`），而是采用中性通用启动器命名 `com.utils.Launcher`（`Launcher.app`）及空白隐私权限声明（`usage_descs` 为空），以极简工具外观配合网页安装步骤降低用户戒心。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列网页终端安装引导参照文案】**
> * `"1. Copy the installation command above. 2. Open the terminal on your device and paste the command, then press the \"Return\" button. 3. Enter your device password and confirm the installation."`（1. 复制上方安装命令。2. 打开设备终端粘贴命令并按「Return」键。3. 输入设备密码并确认安装。）

![阶段 1 实景（同行为序列实验室参照）：伪装开发或辅助安装引导页面，诱导用户在终端执行命令或运行侧载安装器并输入设备密码](../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：触发 Gatekeeper 未公证阻断并诱导人工绕过放行

* **行为序列与强迫交互**：
  1. 受害者挂载 `Launcher.dmg` 并将应用拖拽或直接双击运行 `Launcher.app`。
  2. 由于该包仅为 Ad-hoc 自签名且无有效 Apple Developer ID 证书与公证，首次启动时触发 macOS Gatekeeper 的 `Not Opened` 系统拦截告警。
  3. 攻击链通过网页指引诱导用户绕过阻断（如右键选择「打开」，或进入「系统设置 → 隐私与安全性」点击「仍要打开」），完成未公证侧载包的人工放行。
* **真实诱骗原话 / 界面文案**：

> **【macOS Gatekeeper 系统阻断弹窗参照文案（触发人工绕过节点）】**
> * `"\"Example App\" Not Opened — Apple could not verify \"Example App\" is free of malware that may harm your Mac or compromise your privacy."`（无法打开「Example App」——Apple 无法验证「Example App」是否包含可能损害您的 Mac 或泄露隐私的恶意软件。）

![阶段 2 实景 1（macOS 官方 Gatekeeper 阻断框参照）：未公证应用首启弹出 Not Opened 警告框，提示无法验证不含恶意软件并提供 Done 与 Move to Trash 按钮](../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

![阶段 2 实景 2（macOS 官方系统设置放行界面参照）：诱导进入「隐私与安全性」面板点击「Open Anyway（仍要打开）」拆解首道侧载防线](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：静默调用 `_system` 延迟拉起二阶段 MacSync 窃密链

* **行为序列与强迫交互**：
  1. `Launcher` 获人工放行启动后（`LSUIElement=false` 仅可能短暂闪现），其二进制本身不直接包含窃密或弹窗逻辑。
  2. 进程仅导入唯一行为符号 `_system`，通过 shell 命令从远端延迟拉取并执行第二阶段 `MacSync` JXA 或 AppleScript 载荷，由后续阶段接管伪系统设置/FDA 权限诱导弹窗、钥匙串及浏览器钱包窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（第一阶段二进制明文字符串与 URL 表均为空）。

---

### 真实样本静态逆向与代码对抗特征

* **极简 UDIF DMG 结构**：尾部带 `koly` 签名，采用 `zlib` `78 01` 低压缩流，总大小仅 `117,984` 字节；含 Protective MBR + Primary GPT 分区表（分区类型 `0x2`、`0x80000005`），解压后 `1,353,728` 字节，内含 `3` 个 Mach-O 实体，`has_bg_image=false`。
* **Info.plist 与签名实测**：
  * `CFBundleIdentifier = com.utils.Launcher`、`CFBundleName = Launcher`、`CFBundleExecutable = Launcher`、`LSMinimumSystemVersion = 10.15`、`LSUIElement = false`、`usage_descs` 为空。
  * `CodeSignature`：`signed = true`、`adhoc = true`、`signing_id = com.utils.Launcher`、`entitlements = []`、`certs = []`。
* **极简 Mach-O 符号面延迟加载对抗**：
  * 双架构 `x86_64` + `arm64`，仅链接 `Foundation` 与 `libobjc.A`（`sym_count = 46`，`objc_classes = []`）。
  * 外部行为符号仅含 `_system`，`high_value_strings` 与 `urls` 均为空（仅命中标准 XML 声明 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`），通过极简无特征加载器规避首阶段静态字符串与 IOC 扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地持久化实样的静态与容器逆向剖析档案（无新增外部网页报道链接；关联总览与主事件见 [macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](../../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md) 及 [Mac.c演进为MacSync原生二进制加载器虚构加密钱包Toria分发DMG借iCloud中转窃取钥匙串案](../../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/macOS/01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%9B%B6%E4%B8%BB%E7%95%8C%E9%9D%A2%E9%A6%96%E5%B1%8F%E7%AA%81%E8%A2%AD%E5%BC%B9%E6%A1%86/%E4%BC%AA%E9%80%A0%E7%B3%BB%E7%BB%9F%E7%BB%84%E4%BB%B6%E6%8D%9F%E5%9D%8F%E6%88%96%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E6%8A%A5%E9%94%99%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Mac.c%E6%BC%94%E8%BF%9B%E4%B8%BAMacSync%E5%8E%9F%E7%94%9F%E4%BA%8C%E8%BF%9B%E5%88%B6%E5%8A%A0%E8%BD%BD%E5%99%A8%E8%99%9A%E6%9E%84%E5%8A%A0%E5%AF%86%E9%92%B1%E5%8C%85Toria%E5%88%86%E5%8F%91DMG%E5%80%9FiCloud%E4%B8%AD%E8%BD%AC%E7%AA%83%E5%8F%96%E9%92%A5%E5%8C%99%E4%B8%B2%E6%A1%88.md)）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：`https://bazaar.abuse.ch/sample/12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900/`
  * 实样 SHA-256：`12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900`（归档 SHA-256：`9da4943ab7bdf1ec86a390bdd005d500d9d719f08f60d51b6b7bce3674c51307`）
  * 本地总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacSync_12f1e8ea44fa_12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacSync_12f1e8ea44fae73b.dmg`
