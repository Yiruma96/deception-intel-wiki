# [sample] macOS_MacStealer-Cluster-c005_c005_2cfa236c（macOS MacStealer-Cluster-c005 磁盘映像实样：534 KB DMG 内嵌白底图文背景诱导右键打开绕过 Gatekeeper）

* **攻击类型**：高危权限诱导 · macOS Gatekeeper 侧载绕过（DMG 背景大图视觉图文诱导右键打开 + 后续提权序列）
* **活跃时间与地区**：未披露具体首发活跃时间与受害地域分布（样本收录于 MalwareBazaar macOS 本地核验样本库）
* **涉事软件与样本**：
  * **样本形态与体积**：macOS UDIF DMG 磁盘映像（文件名 `2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.dmg`，体积 `533,922` 字节）
  * **所属恶意家族**：`MacStealer-Cluster-c005`
  * **样本哈希**：DMG 实样 SHA-256 `2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c005_2cfa236c8668_2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-Cluster-c005_2cfa236c866849e3.dmg`
    * 本地解包与归档备份：`诱骗类调研wiki/corpus/samples/unpacked/extra_2cfa236c866849e3/2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.dmg`、`无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：DMG 挂载窗口内嵌背景大图诱导右键安装

* **行为序列与强迫交互**：
  1. 受害者通过浏览器更新、工具软件下载等渠道获取 `533,922` 字节的 `2cfa236c...dmg` 镜像并双击挂载。
  2. 挂载后 Finder 窗口直接加载样本内嵌的定制背景图片（`2cfa236c8668_dmg_background.png`）：纯白底色上方展示大号黑色字体 `SETUP`，其下方以灰色引导文字明确指令受害者右键点击应用图标并选择「打开（Open）」来安装应用，下方中央预留了浅灰色方形图标放置区。
  3. 攻击者将原本属于 UI 控件树文本的引导指令直接像素化绘制于 DMG 背景大图中，以此对抗仅扫描文本控件的浅层界面检测。
* **真实诱骗原话 / 界面文案**：

> **【本样本实提 DMG 背景大图诱骗原话】**
> * `"SETUP"`（安装 / 设置）
> * `"RIGHT CLICK, OPEN TO INSTALL THE APP"`（右键点击，打开以安装应用）

![阶段 1 实景（本样本实提）：SHA-256 前缀 2cfa236c8668 DMG 容器内嵌背景大图，白底显示大幅黑字 SETUP 与灰色提示 RIGHT CLICK, OPEN TO INSTALL THE APP](../../assets/samples/macos/2cfa236c8668_dmg_background.png)

#### 阶段 2：诱导在「隐私与安全性」点击「仍要打开」拆解 Gatekeeper 防线

* **行为序列与强迫交互**：
  1. 当受害者按照背景图指示右键打开未公证应用，或系统触发 Gatekeeper 阻止提示后，攻击链进一步依托系统引导流程促使受害者进入「系统设置 → 隐私与安全性（Privacy & Security）」。
  2. 受害者在「安全性」栏点击「仍要打开（Open Anyway）」，人工解除 macOS 对未签名/未公证侧载载荷的安全拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外话术（系统设置面板由 macOS 原生呈现）。

![阶段 2 实景（同行为序列官方系统参照）：macOS 系统设置「隐私与安全性」面板，显示应用被阻止提示及“仍要打开（Open Anyway）”按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：放行执行主载荷并衔接管理员提权与持久化请求

* **行为序列与强迫交互**：
  1. Gatekeeper 防线被人工放行后，隐藏在 DMG 内的主载荷正式启动。
  2. 在该序列的后续执行阶段，同序列恶意载荷通常会伪装系统驱动或系统组件（如 `com.apple.*` 命名格式）弹出授权对话框索要管理员密码，以完成本地提权、写入持久化守护进程或窃取敏感凭据（注：本样本内层二进制静态字符串经加密封装，运行期具体弹窗内容需动态捕获）。
* **真实诱骗原话 / 界面文案**：本样本内层 Mach-O 二进制未在静态层暴露明文弹窗句子。在同行为序列真实参照界面中，可见伪装系统组件索要密码授权的常见文案：

> **【同行为序列参照界面文案（非本 SHA-256 静态提取）】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。请输入您的密码以允许此操作。）

![阶段 3 实景（同行为序列真实参照）：伪装系统组件弹出 macOS 授权弹窗索取管理员密码以实施提权与持久化](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

---

### 真实样本静态逆向与代码对抗特征

* **背景大图承载诱骗文本对抗（UI 文本隐写）**：
  * 本样本直接在 DMG 容器资源中嵌入白底引导背景图，将 `"SETUP"` 与 `"RIGHT CLICK, OPEN TO INSTALL THE APP"` 固化为位图图像而非可访问性控件树文本，使得依赖文本控件检索的传统界面识别机制难以直接读取引导语境。
* **UDIF 压缩封装与内层静态遮蔽**：
  * `533,922` 字节 DMG 内层载荷字符串经过编译期加密或封装于 UDIF 压缩块内，除背景图像外静态未直接暴露明文弹窗句子与通信地址，需结合挂载时视觉图文与运行期行为序列联动研判。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为本地 MalwareBazaar 验证样本独立剖析归档；关联主题总梳理见 `[总览] 权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（本地 macOS 验证样本库）
  * 完整 SHA-256：`2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d`
  * 本地样本总库归档路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c005_2cfa236c8668_2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-Cluster-c005_2cfa236c866849e3.dmg`
