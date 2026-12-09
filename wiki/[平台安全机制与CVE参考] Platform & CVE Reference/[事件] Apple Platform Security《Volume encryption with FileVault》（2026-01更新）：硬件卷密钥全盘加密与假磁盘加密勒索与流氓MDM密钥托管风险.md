# [事件] Apple Platform Security《Volume encryption with FileVault》（2026-01更新）：硬件卷密钥全盘加密与假磁盘加密勒索与流氓MDM密钥托管风险

* **攻击类型**：全盘加密机制滥用与凭据/恢复密钥诱导（恶意 MDM 强制启用 `FileVault` 并托管恢复密钥实施勒索锁机，以及仿冒系统加密告警窗口套取开机口令与 24 位恢复密钥）
* **活跃时间与地区**：Apple 官方文档更新于 2026 年 1 月 28 日，适用全球搭载 `Apple silicon`、`Apple T2 Security Chip` 及早期 Intel 架构的 macOS 设备（含 `macOS 10.15` 及 `macOS 11+`）；原文为平台加密架构说明，未披露具体在野感染量、发案数或涉案金额
* **涉事软件与样本**：涉及底层硬件与加密组件包括 `FileVault`、`AES-XTS` 加密算法、`Data Protection Class C`、`Secure Enclave`、`AES Engine`、`APFS` 宗卷加密密钥（volume encryption key）、密钥加密密钥（`KEK`）、硬件 `UID`、介质密钥（media key）、`Signed System Volume (SSV)`、`iCloud Keychain`、`Passwords` App、`recoveryOS` 及企业设备管理服务（`MDM`）恢复密钥托管接口；诱骗载体涉及流氓 MDM 配置描述文件及伪造磁盘加密异常提示弹窗；无特定公开样本哈希或域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`FileVault` 硬件密钥体系与恢复密钥机制基线

* **行为序列与强迫交互**：
  1. 本条目依据 Apple 官方《Volume encryption with FileVault in macOS》（2026 年 1 月 28 日更新）并结合相关社工诱导风险场景梳理，原文未披露具体真实受害者案件或特定欺诈话术。
  2. Apple 官方文档详述，`FileVault` 使用 `AES-XTS` 算法对内置及可移动存储卷实施全盘静态加密；在 `Apple silicon` Mac 上基于 `Data Protection Class C` 与卷密钥实现，而在 `Apple silicon` 与 `Apple T2` Mac 上，直连 `Secure Enclave` 的内置存储进一步依托安全隔区硬件与 `AES Engine` 完成密钥保护（外置可移动存储加密不使用 Secure Enclave，沿用无 T2 的 Intel Mac 模式；在 T2 之前机型、非原装内置存储或外置存储上，开启 FileVault 前已删除的数据未加密，仍可能被取证工具恢复）。
  3. 内部卷加密密钥层级全部在 `Secure Enclave` 内部处理且永不暴露给主 CPU：APFS 宗卷及元数据由卷加密密钥加密，后者经由「用户密码 + 硬件 `UID`」保护的密钥加密密钥（`KEK`）封装（在 `macOS 11` 及以后版本中，系统宗卷由 `SSV` 保护，用户数据宗卷由 `FileVault` 加密）。该设计同时达成四项目标：启动解密必须校验用户口令、抵御拆盘暴力破解、支持通过销毁 `Secure Enclave` 内的介质密钥（media key）实现秒级加密擦除（如远程 MDM 擦除指令）、以及修改账户密码时无需重加密整盘。即便用户在初始设置助手中未开启 FileVault，卷本身也已由硬件 `UID` 加密保护；后续开启时立即生效，并借助防重放机制阻止旧的纯 UID 密钥继续解密。
  4. 开启 `FileVault` 时系统会生成一组由 **24 位随机数字与字母**组成的恢复密钥（Recovery Key），用户可在 `System Settings > Privacy & Security > FileVault` 查看，亦可存入钥匙串经 `Passwords` App 提取或通过 `iCloud Keychain` 同步，在 `recoveryOS` 或登录窗口按 `Shift-Option-Return` 解锁；**而在受管理的 Mac 电脑上，组织的设备管理服务（MDM）可选择将该恢复密钥进行远程托管（escrow）**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：流氓 MDM 合规诱骗注册或假加密异常恐吓弹窗触发

* **行为序列与强迫交互**：
  1. 围绕上述恢复密钥托管机制与启动口令门槛，既有攻防分析梳理出两类典型社会工程学与配置诱导攻击路径：
     - **流氓 MDM 密钥托管路径**：攻击者向个人 Mac 用户发送伪装为“企业安全合规/入网认证”的通知，诱导受害者下载安装恶意 MDM 管理描述文件并完成设备注册授权；
     - **假磁盘加密恐吓弹窗路径**：恶意网页或本地恶意应用在屏幕弹出仿冒系统警示窗口，虚构 `FileVault` 加密故障或磁盘即将锁定风险，制造紧迫恐慌情绪。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程强制启用密钥托管或套取开机口令与 24 位恢复密钥

* **行为序列与强迫交互**：
  1. 在流氓 MDM 路径中，攻击者利用获得的 MDM 管理权限向受害 Mac 下发策略，强制开启 `FileVault` 并将个人恢复密钥（PRK）静默托管上报至攻击者控制的后台服务器。
  2. 在假告警弹窗路径中，受惊吓的受害者在非系统原生界面的钓鱼输入框中直接填入 Mac 开机登录密码，或按指引前往系统设置复制并提交 24 位 `FileVault` 恢复密钥。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：改密/擦除锁机勒索或全盘静态数据解密失守

* **行为序列与强迫交互**：
  1. 一旦攻击者通过流氓 MDM 掌握恢复密钥托管权与高权限管理通道，即可远程篡改登录凭据锁定设备进行勒索，甚至滥用 MDM 远程指令令 `Secure Enclave` 擦除介质密钥（media key），导致整卷数据在密码学层面永久不可访问。
  2. 若受害者在假弹窗中泄露登录口令或 24 位恢复密钥，攻击者即可获得在 `recoveryOS` 或登录窗口解锁 `FileVault` 数据卷的完整凭据能力，使硬件级静态全盘加密防线在人为交互层被突破。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Volume encryption with FileVault in macOS - Apple Support](https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/web)
