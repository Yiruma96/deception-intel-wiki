# [sample] macOS MacStealer-Cluster-c115（a6fd2f09）假系统偏好设置密码框窃密样本

* **攻击类型**：密码框诱导 · 仿冒 macOS 系统偏好设置（`System Preferences`）无退路模态密码框窃密
* **活跃时间与地区**：活跃时间与地理分布未披露（来源于本地 macOS 恶意样本数据集 / MalwareBazaar 归档）
* **涉事软件与样本**：恶意家族 `MacStealer-Cluster-c115` · 伪装形态为 `System Preferences` / 应用更新助手 · 载荷文件 `a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.macho`（`810,654` 字节）· SHA-256 `a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba` · 样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c115_a6fd2f09eb81_a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c115_a6fd2f09eb81bf3a.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装投递与启动触发

* **行为序列与强迫交互**：
  1. 攻击者以伪装更新包或 DMG 内应用形式投递 `a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.macho` 载荷。
  2. 诱导受害者在 macOS 桌面双击运行该 Mach-O 可执行文件以进入后续界面交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：假系统密码框弹出与无退路循环索密

* **行为序列与强迫交互**：
  1. 载荷启动后，由非系统认证宿主在桌面弹出仿 `System Preferences` 样式的原生/脚本模态密码框。
  2. 弹窗剥离了常规的 `Cancel` 取消按钮，仅保留单一蓝色提交按钮（如 `Continue` 或 `OK`），阻断用户直接退出交互。
  3. 当用户未输入、操作超时或输入密码未通过 `dscl . -authonly` 校验时，样本以极短间隔原位重弹同款单按钮密码框，形成循环压迫直至获取真实 macOS 登录开机口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗标题冒充 `System Preferences` / 应用更新助手，提示用户输入 macOS 登录密码以继续操作。
>
> **【同行为序列参考界面文案】**
> * `"Required Application Helper. Please enter password for continue."`（“需要应用辅助程序。请输入密码以继续。”）
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 2 实景（同序列真实界面参照）：System Preferences 灰色弹窗，左侧为橙色系统挂锁图标，提示 Required Application Helper. Please enter password for continue.，下方为空白密码输入框与单一蓝色 Continue 按钮，无 Cancel 取消键。](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 2 实景（同序列单按钮变体参照）：灰色圆角系统模态框，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为 Password 输入框与单一 OK 按钮，同样缺少 Cancel 取消键。](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：开机口令获取与本地窃密收割

* **行为序列与强迫交互**：
  1. 受害者被迫在假密码框中输入真实 macOS 登录口令并点击提交后，循环终止。
  2. 恶意载荷获取开机口令，用于后续本地敏感凭据解锁与数据窃取；现有本地静态分析未披露该单包的具体 C2 域名与回传明细。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UI 与宿主对抗特征**：采用系统原生对话框或 `osascript` / AppKit 控件渲染仿系统认证窗，界面控件树文本可读，但宿主并非系统合法认证进程，且刻意省略 `Cancel` 按钮并配合输入校验死循环强制用户提交密码。
* **Mach-O 二进制实测字符串锚点**（从 `a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.macho` 静态提取）：
  ```text
  __stub_helper
  --helper-protocol
  password
  %sthis update   : %04d-%02d-%02d %02d:%02d:%02d
  %snext update   : %04d-%02d-%02d %02d:%02d:%02d
  @_CC_MD4_Update
  !Update
  ,Update
  Supdate_
  key_size_helper
  supdate
  xupdate_
  {update
  }update
  update
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本地单包实测独立剖析档案（关联专题：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`，无外部独立网页报告 URL）
* **真实下载样本**：
  * MalwareBazaar 本地归档样本，完整 SHA-256：`a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c115_a6fd2f09eb81_a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.zip`
  * 样本总库路径（解包载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c115_a6fd2f09eb81bf3a.macho`
  * 本地解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\extra_a6fd2f09eb81bf3a\a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.macho`
