# [事件] Apple Platform Security《Boot process for a Mac with Apple silicon》：芯片只读Boot ROM硬件信任根封堵Bootkit，锁定用户态诱导主战场

* **攻击类型**：高危权限诱导 / 硬件信任根封堵底层持久化后的用户态交互诱骗迁移分析
* **活跃时间与地区**：2020 年（搭载 Apple 芯片的 Mac 发布）至 2024 年 12 月及 2026 年 12 月 · 全球范围（Apple Silicon Mac 官方安全启动架构规范，原文未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：防御基准为搭载 Apple 芯片的 Mac 逐级硬件安全启动链与完整保护机制——SoC 硅片固化只读 Boot ROM、底层引导加载程序（LLB）、安全隔区（Secure Enclave Processor, SEP）本地私钥签名与防重放保护的 `LocalPolicy`（支持 Full Security、Reduced Security、Permissive Security）、主引导加载程序 iBoot、Auxiliary Kernel Collection（AuxKC）、签名系统宗卷（SSV）及系统完整性保护（SIP）；威胁迁移后的用户态交互诱骗载体包括假安装包、Gatekeeper 绕过引导、ClickFix 终端粘贴页、仿系统密码弹窗、TCC 授权诱导及 `.mobileconfig` 配置描述文件（原文未披露具体恶意样本包名或 SHA-256 哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Boot ROM 至 LLB 建立不可篡改芯片级硬件信任根

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《Boot process for a Mac with Apple silicon》，搭载 Apple 芯片的 Mac 在按下电源键上电瞬间，主系统级芯片（SoC）首先直接执行固化在硬件中的不可变只读 **Boot ROM** 代码，初始化基础运行环境并以此作为整机硬件信任链（chain of trust）的唯一起点。
  2. Boot ROM 完成验签后加载并移交控制权给底层引导加载程序（Low-Level Bootloader, LLB），由 LLB 校验数字签名并加载各 SoC 内部核心子系统（如存储、显示、系统管理及雷雳控制器）的配对固件，使未获合法数字签名的固件或 Bootkit 代码在开机最初阶段即被硬件阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：SEP 签名 LocalPolicy 与防重放机制封堵启动策略降级

* **行为序列与强迫交互**：
  1. LLB 负责加载决定系统启动与运行时安全策略的 `LocalPolicy` 文件（用于定义系统处于 Full Security、Reduced Security 或 Permissive Security 策略模式）。
  2. 与由 Apple 中央服务器统一签名的系统软件更新不同，`LocalPolicy` 必须使用仅存在于该台 Mac 专属安全隔区处理器（Secure Enclave Processor, SEP）内部的本地私钥进行签名，外部攻击者无法在脱离物理授权的情况下伪造本地策略文件。
  3. 为防止攻击者将设备回滚至先前处于较低安全级别的旧版 `LocalPolicy`，LLB 会核对 `LocalPolicy` 中的防重放数值（anti-replay value）与安全隔区关联安全存储组件中保存的匹配值，从而在硬件层面封堵操作系统版本回滚与安全策略降级攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：iBoot 验签内核并移交用户态，迫使攻击生态上移

* **行为序列与强迫交互**：
  1. 策略与配对固件核验通过后，控制权交予主引导加载程序 **iBoot**；iBoot 沿信任链继续校验并加载操作系统内核、系统容器以及已授权驱动组件（例如在 Reduced Security 模式下启用的第三方内核扩展集合 Auxiliary Kernel Collection / AuxKC）。
  2. 所有内核集合与签名策略通过密码学验签后，系统方才启动内核并进入受签名系统宗卷（SSV）与系统完整性保护（SIP）约束的完整 macOS 运行环境。
  3. 由于从芯片 Boot ROM 到内核空间均受硬件信任根与签名校验锁死，针对现代 macOS 终端的在野攻击生态呈现显著“上移效应”，普遍放弃成本极高的底层引导链突破，全面转向用户登录桌面后的交互薄弱环节。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：用户桌面态围绕 Gatekeeper、终端粘贴与 TCC/MDM 的交互诱骗接管

* **行为序列与强迫交互**：
  1. 威胁行为体将攻击重心集中在用户拥有合法会话权限的桌面态，通过网页下载假软件安装器、挂载 DMG 镜像提供图文指引诱导右键或终端绕过 Gatekeeper 未签名拦截。
  2. 在更高频的对抗路径中，攻击者配合 ClickFix 假验证码诱骗用户将恶意脚本粘贴至终端运行，并在执行后弹出高仿系统密码输入框骗取本地管理员口令，进而完成 TCC 敏感目录/完全磁盘访问授权或写入 `.mobileconfig` 配置描述文件，在零底层漏洞的情况下实现用户级乃至整机配置接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Boot process for a Mac with Apple silicon - Apple Support](https://support.apple.com/guide/security-pdf/boot-process-secac71d5623/web)
