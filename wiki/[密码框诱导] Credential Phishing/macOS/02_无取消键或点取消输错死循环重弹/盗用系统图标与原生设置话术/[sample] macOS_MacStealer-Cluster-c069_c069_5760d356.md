# [sample] macOS 窃密样本集群 MacStealer-Cluster-c069 伪装 DMG 与无退路单按钮模态索密序列剖析

* **攻击类型**：密码框诱导 / macOS DMG 恶意安装包（伪装应用更新安装包 + 非系统宿主弹出单按钮无取消键模态密码框 + 超时/输错原位死循环重弹序列）
* **活跃时间与地区**：2025–2026 年（本地样本入库验证于 2026-12） · 活跃地区原文未披露 · 单样本 DMG 载体体积 1,692,888 字节
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-Cluster-c069`
  * **样本载荷形态**：UDIF 压缩封装 `.dmg` 磁盘映像（内层文件 `5760d35689cb588e11abd49b445e1096fd88369ffa55ab3ee0e7231b3ec4410f.dmg`，外部加密归档 `5760d35689cb588e11abd49b445e1096fd88369ffa55ab3ee0e7231b3ec4410f.zip`）
  * **伪装标识与话术主题**：弹窗标题冒充 `System Preferences` 或应用更新助手，提示输入 macOS 登录密码以继续
  * **SHA-256 哈希**：DMG 载荷 `5760d35689cb588e11abd49b445e1096fd88369ffa55ab3ee0e7231b3ec4410f`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c069_5760d35689cb_5760d35689cb588e11abd49b445e1096fd88369ffa55ab3ee0e7231b3ec4410f.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c069_5760d35689cb588e.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：DMG 侧载投递与伪装应用启动

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷封装在 `1,692,888` 字节的 `.dmg` 磁盘映像中投递，诱导用户通过侧载挂载映像并双击运行内部伪装更新包或恶意应用。
  2. 载荷将真实业务代码与界面弹窗字符串封装于 UDIF 压缩块或经过编译期加密处理，静态层面未直接暴露明文弹窗语句，需在运行期界面与控件树（UTG）层捕获。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无取消键单按钮模态密码框阻断与死循环索密

* **行为序列与强迫交互**：
  1. 应用启动后，由非系统认证宿主在桌面前端弹出仿 macOS 系统样式的模态密码框（控件树完整可读）。
  2. 在同序列标准压迫交互中，弹窗刻意剥离 `Cancel` 取消按钮，仅保留单一高亮 `Continue`（或 `OK`）确认按钮，配合橙色系统挂锁图标冒充 `System Preferences` 或应用更新助手。
  3. 用户一旦超时未响应或输入的口令未通过校验（如同族使用的 `dscl . -authonly` 校验），程序即在 `0ms` 内原位重弹同款单按钮模态密码框，持续阻断桌面操作直至获取真实开机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同序列界面规格记录）】**
> * 弹窗标题冒充 `System Preferences` 或应用更新助手，提示用户需要应用助手组件或系统变更权限，要求输入 macOS 登录密码以继续。（注：本包静态未直接解压暴露明文句子；以下 2 张截图为同序列标准单按钮死循环索密界面参照。）

![阶段 2 实景 1（同序列真实权限/密码界面参照）：剥离取消键的单按钮 System Preferences 死循环索密框，灰色弹窗配橙色挂锁图标，提示“Required Application Helper. Please enter password for continue.”，下方为空白密码输入框与单一蓝色 Continue 按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 2 实景 2（同序列真实权限/密码界面参照）：同序列单按钮无退路变体对照，灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与单一 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：口令捕获与后台窃密（运行期边界）

* **行为序列与强迫交互**：
  1. 当用户输入真实开机口令并通过校验后，密码框解除死循环阻断，恶意载荷随即利用捕获的系统密码推进后台钥匙串、浏览器凭据及本地敏感数据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与隐藏对抗**：样本主体为 `1,692,888` 字节的 UDIF 压缩 `.dmg` 镜像（`5760d35689cb588e11abd49b445e1096fd88369ffa55ab3ee0e7231b3ec4410f.dmg`），内层载荷字符串经编译期加密或封装在 UDIF 压缩块内，未在镜像外层直接暴露明文提示文本。
* **UI 控件树对抗特征（同序列实测模式）**：采用系统对话框或原生 AppKit 控件渲染，在控件树层面可清晰观测到「非系统认证进程宿主 + 零取消按钮（无 `Cancel`） + 密码输入框」的无退路阻断结构与 `0ms` 原位重弹循环。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立网页报告（本档案基于本地验证样本库单包剖析整理，归属赛道总览档案 `[密码框诱导] Credential Phishing`）。
* **真实下载样本**：
  * 来源池：`local_macos_datasets_verified` / MalwareBazaar 归档
  * DMG 载荷 SHA-256：`5760d35689cb588e11abd49b445e1096fd88369ffa55ab3ee0e7231b3ec4410f`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c069_5760d35689cb_5760d35689cb588e11abd49b445e1096fd88369ffa55ab3ee0e7231b3ec4410f.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c069_5760d35689cb588e.dmg`
