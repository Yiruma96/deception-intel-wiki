# [事件] Apple Platform Security《Magic Keyboard with Touch ID》：外置生物传感器零模板存储架构与48小时密码回退期钓鱼窗口

* **攻击类型**：高危权限诱导 / 外置生物识别硬件架构与系统密码回退期钓鱼窗口分析（基于 Magic Keyboard with Touch ID 零模板存储与主机 Secure Enclave 48 小时密码回退策略，剖析仿冒系统密码框在特定回退时机诱导输入开机明文口令的风险）
* **活跃时间与地区**：2021 年至 2024 年 12 月（Apple Platform Security 文档覆盖 Apple Silicon Mac 及配套带 Touch ID 妙控键盘全系列周期）至今 · 全球范围（原文为 Apple 官方硬件安全架构文档，未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：对照基准为 Apple Magic Keyboard with Touch ID（含带数字小键盘型号）外置生物识别安全架构（涉及硬件公钥加速器 PKA 块、硬件密钥、Apple 受信 CA 根证书公钥、ECDHE 临时密钥协商及 Apple Silicon Mac 主机侧 Secure Enclave 安全隔区与 48 小时未解锁回退密码策略）；对抗对象为在 macOS 桌面弹出伪装原生认证框以套取开机登录密码的窃密木马（原文未披露具体恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外置传感器与主机 Secure Enclave 的安全配对与零模板分工

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《Magic Keyboard with Touch ID》文档，配备触控 ID 的妙控键盘（Magic Keyboard with Touch ID，含带数字小键盘版本）在搭配 Apple Silicon Mac 使用时，仅作为外置生物识别传感器运行；随机附带的键盘在出厂阶段已完成配对，用户亦可自行将独立键盘与 Mac 进行安全配对。
  2. 为保障通信安全，键盘内置用于身份证明（attestation）的硬件公钥加速器（Public Key Accelerator, PKA）模块以及硬件级加密密钥：配对期间，Mac 主机的 Secure Enclave 与键盘侧 PKA 模块会交换根植于 Apple 受信证书颁发机构（CA）的公钥，并借助硬件持有的认证密钥及椭圆曲线 Diffie-Hellman 临时密钥协商（ECDHE）完成双向身份验证与加密通道建立。
  3. 架构约束方面，一台 Magic Keyboard with Touch ID 同一时间仅可安全配对至 **1 台 Mac**，而一台 Mac 最多可保持与 **5 台**不同带触控 ID 妙控键盘的安全配对；键盘上的 Touch ID 传感器与 Mac 内置 Touch ID 传感器彼此互通，指纹采集后均由同一主机 Secure Enclave 完成匹配校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：键盘不存储生物数据且由主机强制执行 48 小时密码回退策略

* **行为序列与强迫交互**：
  1. Apple 官方明确规定，Magic Keyboard with Touch ID 键盘硬件本身**不存储任何生物特征模板（biometric templates）**、**不执行生物特征匹配**，也**不强制执行安全策略**。
  2. 包括“设备超过 **48 小时**未解锁时强制要求输入系统密码”在内的全部安全策略评估与回退裁决，均完全由 Mac 主机侧的 Secure Enclave 负责执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用“需输密重新启用 Touch ID”认知习惯发起假密码框诱导

* **行为序列与强迫交互**：
  1. 在日常工作流中，长期使用 Mac 内置或 Magic Keyboard 外置 Touch ID 完成解锁、付款与系统授权的用户极少在桌面环境下手动输入开机明文密码，但对“48 小时未解锁或重启后系统会要求输入密码以重新启用 Touch ID”这一官方安全策略具备高度熟悉度。
  2. 针对 macOS 的窃密木马常利用用户对该回退策略的条件反射式合规习惯，在非系统认证流程中弹出高仿真原生对话窗口，借助 Touch ID 状态失效或策略超时需要输入密码重新激活的表述，诱导受害者在无防备状态下键入明文登录密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：明文开机口令收割与钥匙串/高权限提权利用

* **行为序列与强迫交互**：
  1. 一旦受害者未核验弹窗所属进程签名即输入 Mac 登录密码，窃密程序即可直接捕获系统明文口令，进而用于解锁本地钥匙串（Keychain）、执行 `sudo` 提权或配合后续敏感文件与凭证窃取。
  2. 依托这一硬件与策略分工机制，端侧防线应将非 macOS 系统认证白名单进程发起的、宣称“需要密码以启用或恢复 Touch ID”的桌面弹窗识别为高置信度伪造系统密码框攻击并及时阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Magic Keyboard with Touch ID - Apple Support](https://support.apple.com/guide/security-pdf/magic-keyboard-with-touch-id-secf60513daa/web)
