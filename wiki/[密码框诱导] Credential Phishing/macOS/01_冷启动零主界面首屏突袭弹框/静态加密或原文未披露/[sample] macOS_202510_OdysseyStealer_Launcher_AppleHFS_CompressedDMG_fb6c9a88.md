# [sample] macOS 2025-10 OdysseyStealer 苹果磁盘映像 Launcher.dmg 实样分析

* **攻击类型**：密码框诱导 · 伪造 DMG 安装载体触发前置假系统密码弹窗窃密
* **活跃时间与地区**：2025-10-13 首次捕获（MalwareBazaar 在野样本；原始档案未披露具体受影响国家/地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族 / 样本标识**：`OdysseyStealer`（`OdysseyStealer-Launcher-DMG`）
  * **伪装载体名称**：`Launcher.dmg`（内含 3 个 `Launcher` Mach-O 切片：2 个 `x86_64` + 1 个 `arm64`）
  * **签名与证书**：无有效开发者证书（`certs` 为空），采用临时自签名（`adhoc=true`，`signing_id`：`Launcher-5555494414cb0224824b4b53b295dfcc07c3e84d`）
  * **C2 / 外联域名与高危权限**：样本内层载荷编译期加密，静态未提取到明文 URL 或 C2 域名；无声明 entitlements
  * **SHA-256 哈希**：`fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e`
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OdysseyStealer-Launcher-DMG_fb6c9a88868e_fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip`
    * 解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OdysseyStealer-Launcher-DMG_fb6c9a88868e86f2.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递与磁盘映像挂载

* **行为序列与强迫交互**：
  1. 攻击者通过仿冒软件下载页或钓鱼链接投递 283,026 字节（约 283 KB）的压缩 UDIF Apple HFS 磁盘映像 `Launcher.dmg`（解压后 1,255,424 字节）。
  2. 受害者下载并双击挂载该 `.dmg` 镜像后，Finder 自动打开磁盘映像窗口，呈现由内嵌背景图构建的视觉引导界面。
* **真实诱骗原话 / 界面文案**：原文未披露前置钓鱼网页或下载页的具体引流话术。

#### 阶段 2：诱导右键绕过 Gatekeeper 启动载荷

* **行为序列与强迫交互**：
  1. 镜像内嵌应用 `Launcher` 仅具备 ad-hoc 签名且无任何开发者证书，直接双击会被 macOS Gatekeeper 拦截提示无法验证开发者。
  2. 挂载窗口背景图通过分步图文卡片与弧形箭头引导受害者执行右键菜单操作，诱导用户手动点选「打开」绕过 Gatekeeper 拦截，从而启动内层 Mach-O 可执行体。
* **真实诱骗原话 / 界面文案**：

> **【本样本 DMG 挂载窗口背景图实提引导文案】**
> * `"1 step Right click"`（第 1 步：右键点击）
> * `"2 step Click \"Open\""`（第 2 步：点击「打开」）

![阶段 2 实景（本样本实提载荷前置诱导界面，SHA-256 前缀 fb6c9a88868e）：浅灰 DMG 挂载背景图，左侧两枚白色圆角标签分别写有 1 step Right click 与 2 step Click "Open"，配鼠标指针与弧形箭头指向右侧应用图标框，诱导用户手动放行未公证载荷](../../../../assets/samples/macos/fb6c9a88868e_dmg_background.png)

#### 阶段 3：前置伪造系统密码弹窗套取开机口令（同家族行为序列参照）

* **行为序列与强迫交互**：
  1. 静态逆向显示内层 3 个 Mach-O 唯一导入的系统 API 为 libc `_system`，表明其在运行期解密字符串后通过 shell 派生后续命令（注：因内层载荷编译期加密，本阶段与阶段 4 的具体弹窗及窃密行为依据 OdysseyStealer 同家族已知动态行为归档）。
  2. 按照 OdysseyStealer 家族运行模式，载荷启动后在展示任何正常应用界面之前，即通过 `osascript` 等方式弹出仿冒 macOS `System Preferences` 的模态密码输入框，以变更系统设置或初始化组件为由诱骗用户输入本机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考假系统密码框文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（「系统偏好设置」想要进行更改。请输入密码以允许此操作。）

![阶段 3 实景（同家族/同序列真实界面参照）：灰色模态系统弹窗，左上角附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：窃密外传与假损坏报错尾窗退场掩护（同家族行为序列参照）

* **行为序列与强迫交互**：
  1. 获取登录口令后，OdysseyStealer 后台静默搜刮 macOS Keychain 钥匙串、浏览器凭据与加密货币钱包数据并外传至 C2 服务器。
  2. 完成窃密后，前台主动弹出伪造的「应用已损坏且无法打开、建议推出磁盘映像」系统警告框，诱导受害者点击「推出磁盘映像」，借此清理挂载痕迹并掩盖后台已完成窃密的事实。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考退场掩护弹窗文案（示例载体名 TinkaOTP）】**
> * `"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（「“TinkaOTP”已损坏，无法打开。您应该推出磁盘映像。」）

![阶段 4 实景（同家族/同序列真实界面参照）：深色系统警告弹窗，左侧附黄色感叹号三角图标，正文提示应用已损坏且无法打开并建议推出磁盘映像，下方提供 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **磁盘镜像容器特征**：
  * 样本为 283,026 字节 zlib 压缩 UDIF `.dmg`（文件头魔数 `78da636018054318`），尾部 Apple Plist 声明 `<string>disk image (Apple_HFS : 4)</string>`。
  * 解压后总计 1,255,424 字节，确认存在窗口背景图（`has_bg_image=true`），但无 `.plist` 安装声明、无安装脚本、无 README 及明文字符串。
* **内层 Mach-O 二进制与签名特征**：
  * 解包共释放 3 个 Mach-O（2 × `x86_64` + 1 × `arm64`），全部采用 ad-hoc 临时签名（`adhoc=true`、`certs` 为空），`signing_id` 为 `Launcher-5555494414cb0224824b4b53b295dfcc07c3e84d`。
  * 唯一外部导入 API 为 libc `_system`（用于 shell 命令派生），其余行为字符串、诱骗 UI 文案及 C2 地址均经编译期加密处理，静态层面零明文 IOC 可直出。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为基于实样静态逆向的独立样本档案；院内关联事件页为 `[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场`）。
* **真实下载样本**：
  * MalwareBazaar 收录实样（SHA-256：`fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e`）
  * 本地样本总库原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OdysseyStealer-Launcher-DMG_fb6c9a88868e_fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip`
  * 本地样本总库解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OdysseyStealer-Launcher-DMG_fb6c9a88868e86f2.dmg`
  * 语料归档本地路径：[fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.dmg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fb6c9a88868e86f2/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.dmg) / [fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/fb6c9a88868e86f2/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip)
