# [sample] macOS MacStealer-Cluster-c072 伪装 DMG 假系统密码框凭据窃密样本（e2395897）

* **攻击类型**：密码框诱导（Credential Phishing）· 非系统宿主伪造原生模态密码框（Fake System Password Prompt）
* **活跃时间与地区**：原文及样本归档未披露具体活跃时间与地理分布（来自 MalwareBazaar 公开恶意样本库）
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-Cluster-c072`
  * **伪装载体与内层样本**：`e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.dmg`（文件大小 `4,534,653` 字节；仿冒目标为 `System Preferences` / 应用更新助手）
  * **SHA-256**：`e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c`
  * **攻击面与触发组件**：macOS 桌面端 DMG 磁盘映像安装器、非系统认证宿主调用原生样式模态密码对话框
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c072_e23958971d44_e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c072_e23958971d445f0e.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意窃密载荷封装于 macOS `.dmg` 磁盘映像文件（`e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.dmg`）中，对外伪装为常规应用更新包或桌面软件安装镜像进行传播投递。
  2. 受害者下载该 `.dmg` 安装包至本地 macOS 主机，进入挂载与启动环节。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导挂载与启动

* **行为序列与强迫交互**：
  1. 受害者侧载挂载 `.dmg` 磁盘映像，并双击运行映像内的伪装应用或更新程序。
  2. 恶意程序在未经过合法系统权限认证中心的情况下于后台启动执行，并准备向桌面用户展示高仿系统样式的授权弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与假密码框凭据诱导

* **行为序列与强迫交互**：
  1. 非系统认证宿主进程主动弹出仿冒 macOS `System Preferences` 或应用更新助手的原生样式模态密码框（控件树中弹窗控件信息完整可读，但宿主并非系统认证组件）。
  2. 弹窗采用“无取消按钮”的单按钮阻断设计，仅提供单一蓝色 `Continue`（或单 `OK`）确认按钮，完全剥离 `Cancel` 退路，迫使受害者必须输入密码才能继续操作。
  3. 后台对输入口令执行校验（如结合 `dscl . -authonly` 验证口令真伪）；一旦用户输入错误密码、空密码或弹窗超时关闭，恶意程序即以 `0ms` 间隔原位死循环重弹同款单按钮索密窗口，持续阻塞桌面交互直至拿到真实开机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗标题冒充 `System Preferences` / 应用更新助手，提示用户输入 macOS 登录密码以继续。
>
> **【同序列参考弹窗界面文案（源自本机实测参照截图）】**
> * 标题栏：`"System Preferences"`（系统偏好设置）
> * 提示语 1：`"Required Application Helper. Please enter password for continue."`（需要应用助手。请输入密码以继续。）
> * 按钮 1：`"Continue"`（继续，无取消按钮）
> * 提示语 2（单 `OK` 变体）：`"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。键入您的密码以允许此操作。）
> * 输入框占位符与按钮 2：`"Password"` / `"OK"`（密码 / 好）

![阶段 3 实景（本机实拍 · 同行为序列真实参照）：剥离取消键的单按钮 System Preferences 假密码框，附橙色系统挂锁、Required Application Helper. Please enter password for continue. 提示语与单一蓝色 Continue 按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 3 实景（本机实拍 · 单按钮变体真实参照）：无取消退路的单 OK 模态密码框，提示 System Preferences wants to make changes. Type your password to allow this. 迫使用户交出管理员开机口令](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：口令校验与凭据收割

* **行为序列与强迫交互**：
  1. 当受害者在死循环压迫下输入真实的 macOS 登录密码并点击确认后，恶意进程捕获明文开机口令并通过校验循环。
  2. 攻击者随即借助获取的系统口令提升访问或解密权限，为后续窃取本地钥匙串、浏览器凭证及敏感用户数据创造条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与静态对抗特征**：样本以 `.dmg`（UDIF 压缩块）格式封装内层载荷（解包文件大小 `4,534,653` 字节）。静态字节排查显示，弹窗提示句与载荷字符串经过编译期加密或封装于 UDIF 压缩块内，静态层面未直接暴露明文弹窗句子，需在运行期桌面 UI 渲染与控件树层捕获。
* **UI 控件树与行为对抗特征**：运行期表现为“非系统认证宿主 + 零取消按钮 + 密码输入框”的高危模态组合，配合输入错误/超时即 `0ms` 原位重弹机制形成无退路强迫交互。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地 MalwareBazaar 实样独立分析档案）。
* **真实下载样本**：
  * 家族归类：`MacStealer-Cluster-c072`（MalwareBazaar 来源样本）
  * 完整 SHA-256：`e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c072_e23958971d44_e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c072_e23958971d445f0e.dmg`
  * 本地核验落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\extra_e23958971d445f0e\e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.dmg`（归档 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.zip`）
