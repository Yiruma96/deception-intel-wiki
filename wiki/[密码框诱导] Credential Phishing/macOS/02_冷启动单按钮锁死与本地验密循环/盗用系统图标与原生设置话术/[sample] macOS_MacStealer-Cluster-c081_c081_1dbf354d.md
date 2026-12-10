# [sample] macOS MacStealer-Cluster-c081 伪装系统设置单按钮死循环假密码框样本剖析（1dbf354d）

* **攻击类型**：密码框诱导（macOS 原生 / 脚本模态假密码框，无取消键单按钮阻断与死循环索密）
* **活跃时间与地区**：原文及样本归档未披露具体活跃时间与受影响地区（收录于本地 macOS 恶意样本库 `malwarebazaar` 归档池，具体受害人数与涉案金额未披露）
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-Cluster-c081`
  * **伪装载体与表面形态**：伪装应用更新包 / DMG 镜像内应用（界面弹窗标题冒充 `System Preferences` / 应用更新助手）
  * **目标平台与攻击面**：macOS 桌面 UI / DMG 安装包 / 系统样式模态密码对话框
  * **样本文件与哈希**：
    * 载荷文件名：`1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.dmg`（文件大小 `3,341,846` 字节）
    * 完整 SHA-256：`1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813`
    * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c081_1dbf354dc194_1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c081_1dbf354dc194aebd.dmg`
    * 本地解包载荷路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\extra_1dbf354dc194aebd\1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：侧载投放与入口启动（DMG 镜像挂载运行）

* **行为序列与强迫交互**：
  1. 样本以 `.dmg` 磁盘镜像（`1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.dmg`）作为分发容器，伪装为应用更新包或普通桌面软件安装镜像。
  2. 用户下载并侧载挂载该 DMG 镜像后，双击运行镜像内的伪装应用程序或更新器入口，触发后续交互链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内模态阻断与假密码框凭据诱导（无取消键单按钮弹窗）

* **行为序列与强迫交互**：
  1. 伪装应用或更新助手启动后，由非系统认证宿主进程在桌面前端弹出高仿 macOS 系统风格的原生模态密码框（AppKit 系统对话框控件渲染）。
  2. 弹窗在视觉上复用系统挂锁图标（橙色锁头）并将标题/主体文案伪装为 `System Preferences`（系统偏好设置）或必需的应用助手组件，制造系统例行授权的假象，要求用户输入 macOS 开机登录密码以继续安装或运行。
  3. 对话框界面刻意剥离 `Cancel`（取消）按钮，仅保留单一的 `Continue` 或 `OK` 确认按钮，切断用户通过点击取消关闭弹窗的常规交互退路，形成单按钮强迫输入阻断。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗标题冒充 `System Preferences` / 应用更新助手，提示用户输入 macOS 登录密码以继续操作。
>
> **【同家族/同行为序列参照界面文案（源自下方实景参照图，非本样本静态直提明文）】**
> * `"System Preferences"`（窗口标题栏：系统偏好设置）
> * `"Required Application Helper. Please enter password for continue."`（需要应用程序助手，请输入密码以继续。）—— 按钮仅 `"Continue"`（继续）
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置”想要进行更改。键入您的密码以允许此操作。）—— 按钮仅 `"OK"`（好）

![阶段 2 实景（同行为序列参照原图）：顶部标题栏显示 System Preferences 的灰色弹窗，左侧为橙色挂锁图标，正文提示 Required Application Helper. Please enter password for continue.，下方为蓝色高亮框密码输入框，右下角仅保留单一蓝色 Continue 按钮而无 Cancel 取消键](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 2 实景（同行为序列参照原图）：同序列单按钮无退路变体，深灰色圆角系统样式弹窗配有橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为带 Password 占位符的输入框与单一 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：口令校验与 0ms 原位死循环重弹

* **行为序列与强迫交互**：
  1. 用户提交密码后，恶意流程对输入的凭据进行本地系统口令有效性校验（如在同序列典型实现中调用 `dscl . -authonly` 校验开机密码真伪）。
  2. 若用户输入错误密码、留空提交或等待超时，弹窗在 `0ms` 内原位重新弹出同款无取消键单按钮模态密码框，持续阻塞桌面交互，形成死循环压迫，直至获取到可通过系统校验的真实 macOS 登录密码为止。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外变体话术，循环重弹时继续复用阶段 2 的单按钮索密弹窗文案。

*(注：本单包实样档案聚焦于静态容器检查与端侧密码框 UI 行为序列剖析，原文及本地样本记录未进一步披露获取开机密码后的 C2 外传地址、钥匙串/钱包窃取路径等下游收割细节。)*

---

### 真实样本静态逆向与代码对抗特征

* **UDIF 压缩封装与静态字符串隐藏**：
  * 样本外层采用 `.dmg`（UDIF 压缩块）封装，文件体积 `3,341,846` 字节；在静态二进制/磁盘镜像检查中，核心弹窗提示句与载荷字符串经过编译期加密或封装于 UDIF 压缩块内，静态扫描未直接暴露明文诱骗句子，需在运行期界面层或通过控件树（UTG）动态捕获。
* **原生控件树渲染与模态劫持机制**：
  * 弹出窗口采用 macOS 原生系统对话框 / AppKit 控件渲染（控件树文本完整可读，未采用图片遮罩或乱码混淆），核心 UI 对抗特征体现为「**非系统认证宿主进程 + 冒充系统设置（`System Preferences`）标题与挂锁图标 + 剥离 `Cancel` 取消按钮 + 校验失败 `0ms` 原位循环重弹**」。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本案为本地单包实样静态与界面行为剖析档案，无外部网页信源链接）。
* **真实下载样本**：
  * 样本来源池：`malwarebazaar`（本地 macOS 恶意样本归档库）
  * 完整 SHA-256：`1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c081_1dbf354dc194_1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c081_1dbf354dc194aebd.dmg`
    * 本地解包载荷：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\extra_1dbf354dc194aebd\1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.dmg`
* **权威网页报告**：无（本篇为本地 MalwareBazaar 实样独立分析档案）。
* 家族归类：`MacStealer-Cluster-c081`（MalwareBazaar 来源样本）
* 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c081_1dbf354dc194_1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c081_1dbf354dc194aebd.dmg`
