# [sample] macOS_AMOS_2025May_FakeGoogleChrome7262_DMG_0fd29654（2025-05-20 AMOS仿Chrome浏览器Google_Chrome_7.26.2.dmg：虚构版本号+1.23MB无公证DMG诱骗更新窃密）

* **攻击类型**：密码框诱导 · 冒充浏览器更新与虚构低版本号的 macOS 恶意 DMG 前置索密
* **活跃时间与地区**：2025-05-20（MalwareBazaar 首次捕获） · 面向通用 macOS Chrome 浏览器用户群体 · 关联定量指标为单包 DMG 磁盘体积 `1,230,187` 字节（约 1.23 MB），zlib 解压后卷体积 `2,291,712` 字节，内含 `3` 个 Mach-O 切片（同源聚簇规模 `cluster_size=45`）
* **涉事软件与样本**：
  * **伪装应用与家族**：仿冒 Google Chrome 浏览器更新安装包 `Google_Chrome_7.26.2.dmg`（正版厂商 `Google LLC` 在 2025 年真实 Chrome 主版本已逾 `136+` 且安装包超 200 MB；本样本随意编造不存在的历史低版本号 `7.26.2` 且体积不足正版 1%） · 所属恶意家族 `AMOS (AtomicStealer)`
  * **代码签名与配置特征**：镜像卷名 `/Volumes/Chrome`，`Info.plist` 指定 `CFBundleExecutable="Chrome"`、`LSUIElement=false`；内层 `3` 个 Mach-O 切片（`x86_64`×2、`arm64`）均为 Ad-Hoc 临时自签，`signing_id` 为 `Chrome-55554944697d854c831c30c39ee5c0d08e5c021d`（`adhoc=true`、`certs=[]`、`entitlements=[]`，无 Google 官方开发者证书与公证信息）
  * **样本哈希**：SHA-256 `0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8` · 原始加密归档 SHA-256 `c4072956490a1392e17d340871a9ffc24c266291d7b6d911452134df90f10b76`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_0fd29654721c_0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_0fd29654721c2984.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（被入侵站点假更新弹窗与恶意搜索广告）

* **行为序列与强迫交互**：
  1. 攻击者依托被入侵网站的“浏览器版本过旧请立即更新”弹窗或恶意搜索广告投放渠道，向 macOS 用户分发名为 `Google_Chrome_7.26.2.dmg`（仅 `1,230,187` 字节）的虚假更新镜像。
  2. 通过虚构早已不存在的极低版本号 `7.26.2` 配合更新提醒，制造浏览器存在安全过期风险的紧迫感，诱使用户下载该无公证安装包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导挂载与高仿 Chrome 安装背景页绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `/Volumes/Chrome` 后，安装窗口展示高度仿冒 Google Chrome 官方宣传风格的自定义背景图（`has_bg_image=true`），底部列有 Chrome 功能卡片，中央留有应用图标槽位。
  2. 图标槽位左右两侧刻意标注 `STEP 1 Right Click` 与 `STEP 2 Click "Open"` 的图文指引，诱使用户跳过默认双击而以右键「Open」（打开）强制执行未签名应用，从而绕过 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：

> **【DMG 安装窗口界面文案】**
> * `"The browser built by Google"`（`Google 打造的浏览器`）
> * `"STEP 1 Right Click"`（`步骤 1：右键点击`）
> * `"STEP 2 Click “Open”"`（`步骤 2：点击“打开”`）
> * `"Stay safe while you browse"` / `"Your tabs, sorted."` / `"The fast way to do things online"`（`浏览时保持安全` / `标签页井井有条` / `更快捷的在线体验`）

![阶段 2 实景（本样本实提载荷前置诱导界面，SHA-256 前缀 `0fd29654721c`）：白底 macOS DMG 安装背景，顶部标题为“The browser built by Google”，中间空白应用框两侧分别标注“STEP 1 Right Click”与“STEP 2 Click “Open””，底部附 Chrome 功能宣传卡片](../../../../assets/samples/macos/0fd29654721c_dmg_background.png)

#### 阶段 3：stub 跳板启动与前置模态系统密码框索密

* **行为序列与强迫交互**：
  1. （静态边界与同族行为说明）内层双架构 Mach-O 切片仅导入 `_system` 符号，属于轻量级 stub 跳板加载器，用于拉起二阶段载荷，核心字符串与外联地址在编译期加密未在静态明文中直出。
  2. 依据同源聚类与 AMOS 家族动态行为链路，二阶段载荷启动后先于任何浏览器界面弹出高仿 macOS `System Preferences` 模态密码框（含橙色挂锁图标与 `OK` 按钮），冒充 Google Chrome 更新授权向受害者索取本机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原归档记录（基于同族动态行为参考，本单包内层 stub 字符串已加密未静态直出）：弹窗标题伪装「Google Chrome 更新」，正文提示「Chrome 需要你的登录密码才能完成更新，请输入：」，配合密码输入框与授权按钮索取开机口令。

![阶段 3 实景（同序列参考 · 前置索密态）：灰色 System Preferences 风格模态密码弹窗，含橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：窃取 Chrome 凭据与假兼容性报错退场掩护

* **行为序列与强迫交互**：
  1. 按 AMOS 同族动态链路，取得系统口令后，窃密器批量读取 Chrome Profile 数据库（Cookie、自动填充、保存密码）、钥匙串登录凭据及加密货币钱包数据，打包压缩后上传至 C2 控制端。
  2. 后台窃密外传完成后，前台故意弹出伪造的兼容性错误提示界面，谎称文件因缺少组件或扩展而存在兼容性问题（提示点击顶栏播放按钮或按 `⌘+R` 启动 `Compatibility Wizard` 自动修复），以此伪装程序无法在当前 Mac 运行，降低受害者对无响应结果的警觉。
* **真实诱骗原话 / 界面文案**：

> **【退场掩护参考界面文案】**
> * `"Please click the ▶️ button on the top bar to continue."`（`请点击顶栏的 ▶️ 按钮以继续。`）
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing."`（`由于兼容性问题，无法打开该文件。这通常发生在缺少必需组件或扩展时。`）
> * `"Launching the "Compatibility Wizard" with ▶️ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（`使用 ▶️（或 ⌘+R）启动“兼容性向导”将解决该问题。它将自动安装最新组件和必需扩展。`）

![阶段 4 实景（同序列参考 · 退场掩护态）：白底报错提示页，顶部提示点击顶栏播放按钮继续，正文称文件因兼容性问题无法打开且缺少组件或扩展，并引导按 ⌘+R 启动 Compatibility Wizard 自动修复，页面无实体按钮](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **容器结构与 `Info.plist` 伪装元数据**：DMG 实样体积 `1,230,187` 字节，文件头 magic `78da`（zlib 压缩流，分块类型 `0x2` / `0x80000005` / `0xffffffff`），解压后卷体积 `2,291,712` 字节，设置 `has_bg_image=true`；镜像内部挂载卷名为 `/Volumes/Chrome`，`Info.plist` 明文可见 `CFBundleExecutable="Chrome"` 与 `LSUIElement=false`，`certs` 与 `urls` 均为空。
* **Mach-O stub 导入表与 Ad-Hoc 签名特征**：内含 `3` 个 Mach-O 切片（`x86_64`×2、`arm64`），符号计数为 `34/35`，Objective-C 类与方法为空，导入表仅含 `["_system"]`；Ad-Hoc 临时签名 `code_sig.signing_id` 为 `Chrome-55554944697d854c831c30c39ee5c0d08e5c021d`（`adhoc=true`、`certs=[]`、`entitlements=[]`），属于依靠最小跳板执行与编译期字符串加密规避静态扫描的投递体。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（捕获日期 `2025-05-20`，情报标签 `AmosStealer, dmg`）
  * 完整 SHA-256：`0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8`（原始归档包 SHA-256：`c4072956490a1392e17d340871a9ffc24c266291d7b6d911452134df90f10b76`）
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_0fd29654721c_0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_0fd29654721c2984.dmg`
