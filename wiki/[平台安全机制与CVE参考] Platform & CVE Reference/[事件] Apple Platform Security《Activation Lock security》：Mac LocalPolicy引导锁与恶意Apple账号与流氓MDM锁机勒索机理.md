# [事件] Apple Platform Security《Activation Lock security》：Mac LocalPolicy引导锁与恶意Apple账号与流氓MDM锁机勒索机理

* **攻击类型**：硬件级激活锁锁机与敲诈勒索（社工诱导在系统设置登录攻击者 Apple Account 或注册恶意 MDM 描述文件触发 Activation Lock 远程锁机勒索）
* **活跃时间与地区**：2024-12（档案追踪收录时间，基于 Apple Platform Security 官方安全文档） · 全球 macOS 生态（重点涉及搭载 Apple 芯片的 Mac 设备启动安全体系） · 定量指标：官方安全机制剖析，未披露具体发案数量与单案勒索金额
* **涉事软件与样本**：
  * 涉及硬件与系统引导组件：搭载 Apple 芯片的 Mac（Apple silicon Mac）、低级引导加载程序（LLB，Low-Level Bootloader）、`recoveryOS`、安全存储组件（Secure Storage Component）、查找（Find My）、激活锁（Activation Lock）、设备管理服务（MDM）
  * 涉及核心安全策略与凭据要素：激活证书（`Activation Certificate`）、`RemotePolicy` 证书（含策略哈希 `rpnh`）、`LocalPolicy` 及 `LocalPolicy` 签名密钥、防重放值（anti-replay value）、MDM 托管绕过码（Bypass Code）
  * 涉及界面入口：`系统设置 > Apple Account`（整机账号登录与查找绑定）、系统设置设备管理 / MDM 注册流程

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以低价软件租借、远程支持或入职测试为名发起接触

* **行为序列与强迫交互**：
  1. 在假冒技术支持、低价租借付费专业软件或假冒企业入职/远程协作等诈骗场景中，攻击者主动向 macOS 用户提供其控制的 Apple Account 凭据或 MDM 注册引导。
  2. 攻击者刻意混淆“仅在 App Store 登录下载软件”与“在系统设置中登录整机 Apple Account”的安全边界，引导受害者将设备绑定至攻击者账户或受管组织。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗分子以「下载付费专业软件」、「远程技术支持」或「入职测试账号」为由，要求受害者在 macOS 系统设置中登录对方提供的 Apple Account 或注册安装指定的设备管理（MDM）配置。

#### 阶段 2：诱导在系统设置登录攻击者 Apple Account 或注册流氓 MDM

* **行为序列与强迫交互**：
  1. 受害者按照引导在 Mac 的「系统设置 > Apple Account」登录攻击者提供的账号（并激活「查找 / Find My」），或完成攻击者下发的恶意 MDM 注册流程。
  2. 设备由此在 Apple 激活服务器端与攻击者的个人 Apple Account 或攻击者控制的 MDM 服务端建立激活锁绑定关系。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：服务端绑定激活锁与 LocalPolicy/RemotePolicy 硬件策略锚定

* **行为序列与强迫交互**：
  1. 在搭载 Apple 芯片的 Mac 上，激活锁由底层硬件启动链条强制执行：每次启动时，低级引导加载程序（LLB）均会校验设备是否存在有效的 `LocalPolicy`，以及策略中的防重放值是否与安全存储组件中保存的值一致。
  2. 若 `LocalPolicy` 缺失、无效或哈希不匹配，LLB 将拒绝启动常规 macOS，转而引导进入 `recoveryOS`；当 `recoveryOS` 检测到设备尚未激活时，会联系 Apple 激活服务器获取有效的激活证书（`Activation Certificate`），再利用证书密钥获取 `RemotePolicy` 证书，结合本地 `LocalPolicy` 密钥生成有效的 `LocalPolicy` 后，LLB 才允许引导常规 macOS。
  3. `RemotePolicy`（及其哈希值 `rpnh`）与「查找」及激活锁状态强绑定（仅在注册、注销、远程锁定或远程抹除等激活锁相关操作时变更），同时强制 `recoveryOS` 的策略始终以最高安全级别启动，阻断通过降级安全策略绕过锁定的企图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远端触发锁机/抹除并利用“抹盘不失效”特性实施勒索

* **行为序列与强迫交互**：
  1. 一旦设备在服务器端完成激活锁绑定，攻击者立即从远端发起远程锁定（Lost Mode）或远程抹除操作，使受害者 Mac 陷入锁定状态。
  2. 即便受害者尝试抹掉磁盘或重装 macOS，激活锁状态在 Apple 服务器端及启动校验链中依然持续生效，缺失有效 `LocalPolicy` 的设备无法正常进入系统。
  3. 在 `recoveryOS` 中触发激活锁后，系统仅接受开启激活锁的个人 Apple Account 凭据、开启激活锁的本地用户原设备密码，或由 MDM 服务端预先托管的绕过码（Bypass Code）来解除锁定；受害者因无法提供上述凭据而被彻底锁死硬件，攻击者随即以解锁为条件索要赎金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Activation Lock security - Apple Support](https://support.apple.com/guide/security/activation-lock-security-sec0f8dfd030/web)
