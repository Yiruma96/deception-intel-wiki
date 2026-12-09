# [sample] macOS_AMOS_2024Dec_YouTubeCreatorCanonLibrary_DMG_6e75ee9d（2024-12-13 AMOS定向YouTube创作者鱼叉CanonPrivateLibraryForYouTubePartners2024.dmg：假品牌商单工具窃取频道Cookie与钥匙串）

* **攻击类型**：密码框诱导 · 冒充品牌商业合作素材库的 macOS 定向鱼叉 DMG 与窃密投放器
* **活跃时间与地区**：2024-12-13（MalwareBazaar 首次捕获） · 定向全球 YouTube 内容创作者 Mac 群体 · 关联定量指标为单包 DMG 磁盘体积 `485,175` 字节（约 485.2 KB），zlib 解压后卷体积 `1,763,328` 字节，内含 `3` 个裸 Mach-O 切片
* **涉事软件与样本**：
  * **伪装应用与家族**：冒充佳能（Canon）面向 YouTube 合作创作者的专属素材/插件库（交付文件名 `CanonPrivateLibraryForYouTubePartners2024.dmg`） · 所属恶意家族 `AMOS (AtomicStealer)` / `AMOS-CreatorPhish`
  * **代码签名与结构特征**：CodeDirectory 采用 Ad-Hoc 临时自签，`signing_id` 为 `CanonPrivateLibraryForYouTubePartners2024-55554944b52d8f5ffed53c20b6557003df0af609`（`signed=true`、`adhoc=true`、`certs=[]`、`entitlements=[]`，无 Apple Developer ID 证书链与公证记录）；DMG 内无 `.app` bundle `Info.plist` 清单及明文脚本
  * **样本哈希**：SHA-256 `6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb` · 原始加密归档 SHA-256 `4ce55411a3dddbfe674976394ad75f7d74d4f646fc16fe8791d094ecdc4a22c8`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-CreatorPhish_6e75ee9dae01_6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-CreatorPhish_6e75ee9dae01d079.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（YouTube 创作者商业合作鱼叉投递）

* **行为序列与强迫交互**：
  1. 攻击者面向拥有高粉丝量频道的 YouTube 内容创作者实施垂直定制鱼叉攻击，冒充知名影像品牌佳能（Canon）发送商业推广合作私信或电子邮件。
  2. 对方以提供“佳能 2024 合作创作者专属私有素材/插件库”为由，诱导目标下载并挂载体积仅 `485,175` 字节（约 485.2 KB）的 `CanonPrivateLibraryForYouTubePartners2024.dmg`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导挂载与右键“Open”绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击挂载 DMG 后，Finder 窗口呈现紫蓝波浪渐变的自定义背景图（`has_bg_image=true`），内含圆角图标占位与两步图文操作指引。
  2. 背景文案明确指导用户先对图标执行右键点击（Right Click），再在右键菜单中点击「OPEN」（打开），从而手动绕过 macOS Gatekeeper 对未公证可执行文件的常规双击阻断。
* **真实诱骗原话 / 界面文案**：

> **【DMG 安装窗口界面文案】**
> * `"Step one RIGHT CLICK"`（`第一步：右键点击`）
> * `"Step two CLICK “OPEN”"`（`第二步：点击“打开”`）

![阶段 2 实景（本样本实提载荷前置诱导界面，SHA-256 前缀 `6e75ee9dae01`）：紫蓝波浪渐变 DMG 安装背景，半透明框内标注“Step one RIGHT CLICK”鼠标图标与“Step two CLICK “OPEN””手指点击图标，引导用户右键启动绕过 Gatekeeper](../../../../assets/samples/macos/6e75ee9dae01_dmg_background.png)

#### 阶段 3：裸 Mach-O 管道拉起与假系统密码框循环索密

* **行为序列与强迫交互**：
  1. 镜像内不含标准 `.app` 安装包清单与安装脚本（`plists=[]`、`scripts=[]`），内层 `3` 个裸 Mach-O 切片（`x86_64`×2、`arm64`）仅导入 `_popen` 函数，通过管道拉起 shell 执行二阶段载荷；高价值提示文本与外联 URL 在编译期加密隐藏。
  2. （静态边界与同族行为说明）因本样本明文脚本与高价值字符串静态全空，弹窗逐字文本未在静态字节中直接还原；按 AMOS 家族既定动态链路，进程通过 `_popen` 驱动 `osascript` / 原生系统认证样式面板，以合作工具更新或安装媒体解码组件为借口索取 macOS 登录口令，保留 `Cancel / OK` 双按钮并在取消或验密失败后切换为递进报错重试界面，迫使用户交出真实密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原归档记录（基于 AMOS 家族动态参考，本单包静态高价值字符串已加密未直出）：弹窗冒充「Canon Private Library for YouTube Partners 需要更新以继续」，要求「请输入您的登录密码以安装媒体解码组件」，提供「好 / 取消」双按钮并在输错后循环重弹。

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁写“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：经本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：窃取频道会话 Cookie 与钥匙串凭据

* **行为序列与强迫交互**：
  1. 按 AMOS 家族动态行为链路与相关情报，载荷取得系统登录密码后遍历 `login.keychain`、Chrome / Safari 浏览器 Cookie 与保存凭据、MetaMask / Exodus 加密货币钱包并打包外传（本样本静态未见明文 URL，C2 需在动态运行期解密）。
  2. 窃取到的 Google / YouTube 活跃登录会话 Cookie 被攻击者直接用于异地劫持受害者的百万粉丝级 YouTube 频道，篡改频道外观并推流加密货币诈骗直播。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与分块封装特征**：磁盘实样体积 `485,175` 字节，文件头 magic `78da636018054318` 指向 zlib 压缩流封装的 UDIF 容器；解包分块类型为 `0x2`、`0x80000005`（ZLIB 块）与 `0xffffffff`（结束符），解压后卷数据 `1,763,328` 字节，设置 `dmg.has_bg_image=true`，无 `plists`、无明文 `scripts`、无静态可读 URL。
* **签名标识与裸 Mach-O 编译期加密特征**：
  * CodeDirectory Ad-Hoc 签名标识直接包含品牌鱼叉字符串：`CanonPrivateLibraryForYouTubePartners2024-55554944b52d8f5ffed53c20b6557003df0af609`（`signed=true`、`adhoc=true`、`certs=[]`、`entitlements=[]`）。
  * 内含 `3` 个 Mach-O 切片（`x86_64`×2、`arm64`），各含 `19` 条 load commands、`61` 个符号，Objective-C 类与方法为空，导入符号表仅见 `_popen`；静态明文字符串被编译期加密，表现为不透明二进制投放形态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（捕获日期 `2024-12-13`，情报标签 `AmosStealer, dmg`）
  * 完整 SHA-256：`6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb`（原始归档包 SHA-256：`4ce55411a3dddbfe674976394ad75f7d74d4f646fc16fe8791d094ecdc4a22c8`）
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-CreatorPhish_6e75ee9dae01_6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-CreatorPhish_6e75ee9dae01d079.dmg`
