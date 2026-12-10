# [sample] macOS 2026-01 MacSync 伪造 Web3 游戏镜像 oathBound.dmg 实样分析

* **攻击类型**：密码框诱导 · 伪装 Web3 游戏客户端载体诱导启动窃密
* **活跃时间与地区**：2026-01-03 首次捕获（MalwareBazaar 在野样本，标签 `dmg, infostealer, MacSync`；原始档案未披露具体受影响国家/地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族 / 样本标识**：`MacSync`（`MacSync-FakeGame-DMG`）
  * **伪装应用与载体名称**：伪造独立/Web3 游戏 `OathboundLegends`（原始载体名 `oathBound_cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg`，`CFBundleIdentifier`：`com.utils.OathboundLegends`，`CFBundleName`/`CFBundleExecutable`：`OathboundLegends`）
  * **签名与证书**：无开发者证书（`certs` 为空），采用临时自签名（`adhoc=true`，`signing_id`：`com.utils.OathboundLegends`，无 entitlements）
  * **C2 / 外联域名与高危权限**：外层 Mach-O 静态无明文 URL 或 C2 地址
  * **SHA-256 哈希**：`cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59`
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync-FakeGame-DMG_cbe6067a9e1a_cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip`
    * 解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync-FakeGame-DMG_cbe6067a9e1a2f40.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Web3 游戏试玩社工引流与超小体积镜像投递

* **行为序列与强迫交互**：
  1. 攻击者以 Discord/X 私信邀请测试或伪造游戏下载站形式，诱导 Web3 玩家与游戏测试者下载试玩虚构游戏 `Oathbound Legends`。
  2. 实际投递的 `oathBound.dmg` 体积仅为 113,986 字节（约 113 KB，解压后 1,333,248 字节），远小于任何真实 macOS 图形游戏安装包；镜像内无安装背景图与脚本，仅封装冒牌应用包 `com.utils.OathboundLegends`。
* **真实诱骗原话 / 界面文案**：原文未披露 Discord/X 私信或伪造游戏下载站点的具体引流原话。

#### 阶段 2：诱导右键放行未公证伪装游戏应用

* **行为序列与强迫交互**：
  1. 该伪装应用 `Info.plist` 设置 `LSUIElement=false`（正常在 Dock 栏展示图标与窗口），最低系统要求 `LSMinimumSystemVersion` 为 `10.15`。
  2. 因应用仅为 ad-hoc 自签名且无有效开发者证书，Gatekeeper 阻拦直接双击打开，攻击者引导受害者通过右键「打开」放行运行。
  3. 应用启动后仅依赖 `_system` 符号派生 shell 命令，并按 MacSync 同族机制解码多层 base64+gzip 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面引导文案。

#### 阶段 3：前置伪造系统密码框与自绘认证框索密（同家族行为序列参照）

* **行为序列与强迫交互**：
  1. 依据 MacSync 家族及对应样本动态分析特征，程序在展示游戏加载画面或启动初始化前，通过原生系统风格模态弹窗或自绘 WebView/Canvas 界面弹出假密码输入窗口。
  2. 界面以系统设置变更、游戏组件加载或钱包安全校验为名，诱骗受害者输入 macOS 登录密码（部分同族分支进一步联动索取加密钱包解锁口令或助记词）。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考假系统密码框文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（「系统偏好设置」想要进行更改。请输入密码以允许此操作。）

![阶段 3 实景（同家族/同序列真实界面参照）：灰色模态系统弹窗，左上角附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：窃密回传与假损坏报错尾窗掩护（同家族行为序列参照）

* **行为序列与强迫交互**：
  1. 获取凭据后，MacSync 载荷在后台收集 macOS 钥匙串、浏览器凭据与 Cookie、加密货币钱包扩展及本地敏感文件并回传至 C2 服务器（部分变体具备后续 RAT 远控下发能力）。
  2. 窃密完成后，前台弹出伪造的「应用已损坏且无法打开、建议推出磁盘映像」报错框，诱导用户点击「推出磁盘映像」自行销毁现场，掩盖感染事实。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考退场掩护弹窗文案（示例载体名 TinkaOTP）】**
> * `"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（「“TinkaOTP”已损坏，无法打开。您应该推出磁盘映像。」）

![阶段 4 实景（同家族/同序列真实界面参照）：深色系统警告弹窗，左侧附黄色感叹号三角图标，正文提示应用已损坏且无法打开并建议推出磁盘映像，下方提供 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 载体与伪装 `Info.plist` 元数据**：
  * 样本为 113,986 字节 zlib 压缩 UDIF DMG（文件头魔数 `0x78016360` / `7801636018054338`，尾部 `koly`），解压后 1,333,248 字节；卷内 `has_bg_image=false`、无安装脚本。
  * 内嵌唯一 `Info.plist` 声明：`CFBundleIdentifier` = `com.utils.OathboundLegends`、`CFBundleName` = `OathboundLegends`、`CFBundleExecutable` = `OathboundLegends`、`LSMinimumSystemVersion` = `10.15`、`LSUIElement` = `false`（采用通用 `com.utils.*` 前缀而非真实游戏发行商域名）。
* **Mach-O 切片与最小化导入表**：
  * 解包包含 3 个 `x86_64`/`arm64` Mach-O 切片，全部为 `adhoc=true`、`signing_id=com.utils.OathboundLegends`、`certs=[]`、`entitlements=[]`。
  * 链接框架仅 `Foundation` 与 `libobjc.A`（无 AppKit 原生窗口控件符号），导出/导入符号仅 `_system`，ObjC 类表与明文字符串均为空，除 Apple plist DTD 声明外无任何明文 URL/C2 字符串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为基于实样静态逆向的独立样本档案；院内关联事件页为 `[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场`）。
* **真实下载样本**：
  * MalwareBazaar 收录实样（SHA-256：`cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59`）
  * 本地样本总库原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync-FakeGame-DMG_cbe6067a9e1a_cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip`
  * 本地样本总库解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync-FakeGame-DMG_cbe6067a9e1a2f40.dmg`
  * 语料归档本地路径：[cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cbe6067a9e1a2f40/cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg) / [cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/cbe6067a9e1a2f40/cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip)
