# [sample] macOS_MacStealer-Cluster-c010_c010_a349425a（macOS MacStealer-Cluster-c010 磁盘映像实样：1.16 MB DMG 内嵌两步法右键打开图文背景绕过 Gatekeeper）

* **攻击类型**：高危权限诱导 · macOS Gatekeeper 侧载绕过（DMG 背景大图两步法图文诱导右键打开 + 后续提权序列）
* **活跃时间与地区**：未披露具体首发活跃时间与受害地域分布（样本收录于 MalwareBazaar macOS 本地核验样本库）
* **涉事软件与样本**：
  * **样本形态与体积**：macOS UDIF DMG 磁盘映像（文件名 `a349425af65989db70b635ef6913ad4d6d17a02eb87bd8e32bc57298f65a202a.dmg`，体积 `1,155,817` 字节）
  * **所属恶意家族**：`MacStealer-Cluster-c010`
  * **样本哈希**：DMG 实样 SHA-256 `a349425af65989db70b635ef6913ad4d6d17a02eb87bd8e32bc57298f65a202a`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c010_a349425af659_a349425af65989db70b635ef6913ad4d6d17a02eb87bd8e32bc57298f65a202a.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-Cluster-c010_a349425af65989db.dmg`
    * 本地解包与归档备份：`诱骗类调研wiki/corpus/samples/unpacked/extra_a349425af65989db/a349425af65989db70b635ef6913ad4d6d17a02eb87bd8e32bc57298f65a202a.dmg`、`无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/a349425af65989db70b635ef6913ad4d6d17a02eb87bd8e32bc57298f65a202a.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：DMG 挂载窗口内嵌深色半透明两步法图文诱导

* **行为序列与强迫交互**：
  1. 受害者通过假冒软件/浏览器更新等外部引流渠道下载 `1,155,817` 字节的 `a349425a...dmg` 磁盘映像并双击挂载。
  2. Finder 挂载窗口加载内嵌定制背景图片（`a349425af659_dmg_background.png`）：深色光泽纹理背景中央覆盖一张半透明圆角提示卡片，上半部分并列给出带鼠标与光标图标的两步操作指引，下半部分留出圆角矩形图标放置框，引导受害者对载荷图标执行「右键点击 → 点击 Open」以避开直接双击触发的 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：

> **【本样本实提 DMG 背景大图诱骗原话】**
> * `"1 STEP RIGHT CLICK"`（第 1 步 右键点击）
> * `"2 STEP CLICK “OPEN”"`（第 2 步 点击「打开」）

![阶段 1 实景（本样本实提）：SHA-256 前缀 a349425af659 DMG 内嵌深色背景大图，中央半透明卡片以鼠标和光标图标标注 1 STEP RIGHT CLICK 与 2 STEP CLICK “OPEN”](../../assets/samples/macos/a349425af659_dmg_background.png)

#### 阶段 2：诱导进入「隐私与安全性」点击「仍要打开」人工放行

* **行为序列与强迫交互**：
  1. 当右键打开流程受新版系统策略拦截或用户首次双击被拒时，攻击链引导受害者打开「系统设置 → 隐私与安全性（Privacy & Security）」。
  2. 在「安全性」区域点击「仍要打开（Open Anyway）」按钮，确认放行未公证的恶意二进制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外话术（系统设置面板由 macOS 原生呈现）。

![阶段 2 实景（同行为序列官方系统参照）：macOS 系统设置「隐私与安全性」面板，显示应用被阻止提示及“仍要打开（Open Anyway）”放行按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：放行启动主载荷并衔接系统变更授权弹窗

* **行为序列与强迫交互**：
  1. 人工绕过 Gatekeeper 防线并运行主载荷后，同序列窃密载荷往往进一步在系统层面发起管理员密码索取或 TCC 隐私权限请求，冒充 `com.apple.*` 系统服务组件诱导用户键入密码以完成持久化驻留或高敏数据采集（注：本样本内层载荷字符串封装于 UDIF 压缩块且静态加密，运行期具体弹窗文本需动态捕获）。
* **真实诱骗原话 / 界面文案**：本样本内层二进制未在静态层暴露明文弹窗句子。在同行为序列真实参照界面中，可见伪装系统组件索要密码授权的典型界面文案：

> **【同行为序列参照界面文案（非本 SHA-256 静态提取）】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。请输入您的密码以允许此操作。）

![阶段 3 实景（同行为序列真实参照）：伪装系统组件弹出 macOS 授权弹窗索取管理员密码以写入持久化守护进程或实施提权](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

---

### 真实样本静态逆向与代码对抗特征

* **图文一体化背景图规避文本检测**：
  * 样本将两步绕过指引（`"1 STEP RIGHT CLICK"` / `"2 STEP CLICK “OPEN”"`）与鼠标交互图示直接渲染在 DMG 背景位图 `a349425af659_dmg_background.png` 中，不依赖传统控件树文本节点承载诱导话术。
* **UDIF 压缩块与加密载荷边界**：
  * `1,155,817` 字节的 DMG 容器内层载荷字符串经过编译期加密或封装于 UDIF 压缩块内，静态分析未直接暴露明文弹窗对话或外传域名，须在运行期界面层捕获真实弹窗及后续行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为本地 MalwareBazaar 验证样本独立剖析归档；关联主题总梳理见 `[总览] 权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（本地 macOS 验证样本库）
  * 完整 SHA-256：`a349425af65989db70b635ef6913ad4d6d17a02eb87bd8e32bc57298f65a202a`
  * 本地样本总库归档路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c010_a349425af659_a349425af65989db70b635ef6913ad4d6d17a02eb87bd8e32bc57298f65a202a.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-Cluster-c010_a349425af65989db.dmg`
