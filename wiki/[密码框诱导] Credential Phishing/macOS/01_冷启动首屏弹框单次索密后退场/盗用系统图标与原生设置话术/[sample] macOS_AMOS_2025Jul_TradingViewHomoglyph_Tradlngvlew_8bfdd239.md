# [sample] macOS_AMOS_2025Jul_TradingViewHomoglyph_Tradlngvlew_8bfdd239（2025-07-07 AMOS双字母同形域名tradlngvlew[.]com投毒T_View-desktop.dmg：瞄准金融加密交易员窃取钥匙串与钱包）

* **攻击类型**：密码框诱导 · 双字母同形域名仿冒交易终端的 macOS 恶意 DMG 与前置模态系统密码框窃密
* **活跃时间与地区**：2025-07-07（MalwareBazaar 首次捕获） · 定向金融证券与加密货币交易员 Mac 群体 · 关联定量指标为单包 DMG 磁盘体积 `1,363,980` 字节（约 1.36 MB）
* **涉事软件与样本**：
  * **伪装应用与家族**：仿冒金融行情客户端 `TradingView Desktop`（交付文件名 `T_View-desktop.dmg`，正版开发商为 `TradingView, Inc.`） · 所属恶意家族 `AMOS (AtomicStealer)` / `AMOS-TradingView`
  * **钓鱼投递域名**：双字母同形伪造域名 `tradlngvlew[.]com`（以小写 `l` 同时替换 `tradingview` 中的两处 `i`，并叠加 `-verification-us-com` 权威感后缀，仿冒正版 `tradingview[.]com`）
  * **代码签名与压缩对抗**：无 Apple Developer ID 官方签名与公证；DMG 采用 `0x80000007`（LZFSE）压缩块封装，导致常规 UDIF 解析器无法直接解压容器内文件系统
  * **样本哈希**：SHA-256 `8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f` · 原始加密归档 SHA-256 `3ea68eddf17d750345e8cb5d57f89fe1789cb0aa1b4c351ba7156f0bbd2e4e54`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-TradingView_8bfdd239da69_8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-TradingView_8bfdd239da6948b4.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（双字母同形域名视觉欺骗分发）

* **行为序列与强迫交互**：
  1. 攻击者通过搜索引擎竞价广告或交易社群私信，将金融及加密货币交易员引导至高度相似的双字符形似域名 `tradlngvlew[.]com`（利用无衬线字体下 `l` 与 `i/I` 的视觉近似性欺骗）。
  2. 克隆的 TradingView 验证/下载落地页诱使受害者下载仅 `1,363,980` 字节（1.36 MB）的无公证磁盘映像 `T_View-desktop.dmg`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原归档记录（同族与情报参考）：克隆下载页以「下载 TradingView Desktop，解锁多屏图表与实时预警」或客户端账户验证名义分发安装包。

#### 阶段 2：诱导挂载与右键点击“Open”绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者挂载 DMG 后，Finder 安装窗口内含分步引导画面，指引受害者先右键点击 `Trading View` 应用图标，随后在弹出菜单中点击「Open」（打开）。
  2. 借此手动操作流程直接绕过 macOS Gatekeeper 对无公证下载程序的默认阻止。
* **真实诱骗原话 / 界面文案**：

> **【同品牌投毒界面参考文案】**
> * `"1 Right Click on the icon below"`（`1 右键点击下方图标`）
> * `"2 Click open"`（`2 点击打开`）

![阶段 2 实景（同品牌 `TradingView` 真实投毒诱导参照）：macOS Finder 窗口内叠加“1 Right Click on the icon below”与“2 Click open”分步指引，Trading View 图标已展开右键菜单并高亮选中 Open，用于引导绕过 Gatekeeper](../../../../assets/samples/macos/ref_lab_objsee_tradingview_dmg_lure.png)

#### 阶段 3：启动前置模态系统密码框索密

* **行为序列与强迫交互**：
  1. （静态边界与同族行为说明）由于本单包采用 LZFSE（`0x80000007`）压缩块封装，本地常规解包未能解压出内部脚本与 Mach-O 明文；按 `AMOS-TradingView` 同族动态行为序列，应用启动后在展示任何真实行情终端主界面之前，先行弹出模态 `System Preferences` 样式密码输入框（含橙色挂锁图标与 `OK` 按钮）。
  2. 弹窗以安装初始化、安全组件校验或保存交易凭据为借口套取受害者的 macOS 开机登录密码（部分同族链路亦会前置仿客户端账户登录框收集交易所账号口令后再弹假系统框）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原归档记录（基于 `AMOS-TradingView` 同族动态参考，本单包因 LZFSE 压缩未静态解包）：客户端以「登录你的 TradingView 账户」或「系统需要你的密码以保存交易凭据」名义诱骗输入密码，并弹出 `System Preferences wants to make changes. Type your password to allow this.` 样式模态索密框。

![阶段 3 实景（同序列参考 · 前置索密态）：灰色 System Preferences 风格模态密码弹窗，含橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：窃取钥匙串/钱包与假损坏警告退场掩护

* **行为序列与强迫交互**：
  1. 按 AMOS 同族动态行为链路，载荷在获取真实口令后调用接口导出 `login.keychain` 钥匙串、交易所会话 Cookie 与 MetaMask / Exodus 等加密货币钱包数据并外传至控制端。
  2. 凭据收割完成后，前台主动弹出伪造的“应用已损坏且无法打开、建议推出磁盘映像”系统警告窗，诱导受害者主动点击 `Eject Disk Image` 卸载镜像，掩盖后台已完成静默窃密的事实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同序列参考 · 退场掩护态）：深色系统警告弹窗，左侧黄色感叹号三角图标，提示应用已损坏且无法打开、建议推出磁盘映像（画面参考弹窗含 Eject Disk Image 与 Cancel 按钮），用以消除受害者疑虑并诱导自行清理映像](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **容器实测与 LZFSE 压缩对抗**：本地磁盘实样 `8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg` 精确体积为 `1,363,980` 字节；DMG 块列表识别为 `['0x2', '0x80000007', '0xffffffff']`，其中 `0x80000007` 对应 Apple LZFSE 压缩块。该压缩方式使常规静态解包工具直接返回 `unsupported_compression`（`decompressed_bytes=0`、`fs_info=null`），内部 `plists`、`scripts`、Mach-O 切片与字符串在未解压的容器层完全不可见，静态分析需先经完整 LZFSE 解压或结合运行期行为捕获。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（捕获日期 `2025-07-07`，情报标签 `AmosStealer, dmg, tradlngvlew.com-verification-us-com`）
  * 完整 SHA-256：`8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f`（原始归档包 SHA-256：`3ea68eddf17d750345e8cb5d57f89fe1789cb0aa1b4c351ba7156f0bbd2e4e54`）
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-TradingView_8bfdd239da69_8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-TradingView_8bfdd239da6948b4.dmg`
