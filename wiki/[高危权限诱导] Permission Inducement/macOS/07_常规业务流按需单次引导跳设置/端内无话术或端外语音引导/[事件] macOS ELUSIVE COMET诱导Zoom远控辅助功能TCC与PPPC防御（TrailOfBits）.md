# [事件] macOS ELUSIVE COMET 诱导 Zoom 远控辅助功能 TCC 与 PPPC 防御（Trail of Bits）

* **攻击类型**：社会工程诱导与高危权限滥用（Initial Access / Execution）
* **活跃时间与地区**：2025-04-17 公开披露（案例中伪造访谈排期为 2025-04-15） · 针对全球区块链与安全行业高管 · 原文指出威胁组织 ELUSIVE COMET 已通过此类社工攻击累计窃取数百万美元加密货币
* **涉事软件与样本**：合法客户端 Zoom（滥用远程控制功能及 macOS 辅助功能 TCC 授权）；仿冒“Bloomberg Crypto”社工基础设施，包含 X 傀儡账号 `@KOanhHa`、`@EditorStacy`，邮箱 `bloombergconferences[@]gmail.com`，Calendly 预约页 `calendly[.]com/bloombergseries`、`calendly[.]com/cryptobloomberg`，以及 Zoom 会议链接 `https://us06web[.]zoom[.]us/j/84525670750`（会议号 `845-256-70750`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒权威媒体邀约与非官方渠道引流

* **行为序列与强迫交互**：
  1. 两个伪装成“Bloomberg Crypto”栏目方的 X 傀儡账号（`@KOanhHa`、`@EditorStacy`）私信联系 Trail of Bits CEO Dan Guido，邀请其参与媒体访谈。
  2. 攻击者拒绝通过企业邮箱对接，强制引导目标前往非彭博官方的 Calendly 页面预约 30 分钟视频访谈，并由个人 Gmail 账号下发附带 Zoom 链接的日历邀请。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Bloomberg Crypto 的 Calendly 预约页与会议邀请文案】**
> * `"Bloomberg Editorial Interview - April Segment"`（彭博编辑部访谈——四月期）
> * `"Thank you for letting us share your story. Please book a time—we look forward to chatting with you!"`（感谢您让我们分享您的故事。请预约一个时间——我们期待与您交流！）
>
> **【原文转述话术】**
> * 攻击者借“Bloomberg Crypto”系列栏目访谈名义发起邀约，回避官方邮件核验，要求直接通过非官方 Calendly 链接排期。

![阶段 1 实景（报告原图）：攻击者仿冒“Bloomberg Crypto”搭建的 Calendly 预约页面与发自非官方 Gmail 的 Zoom 会议邀请详情](../../../../assets/report_screenshots/p1_perm/blog-trailofbits-com-de3ab3a236_b5834eff.png)

#### 阶段 2：会议中篡改显示名并诱导批准远程控制

* **行为序列与强迫交互**：
  1. 攻击者安排看似正常的商务视频会议，在受害者开启屏幕共享、注意力集中于对话交流时发起 Zoom 远程控制请求。
  2. 攻击者预先将参会显示名改为 `"Zoom"`，使远控授权弹窗在视觉上近似无害的客户端系统提示，利用用户日常习惯性点击“批准”的行为完成接管授权。
* **真实诱骗原话 / 界面文案**：

> **【伪造主体名称的 Zoom 远程控制请求弹窗】**
> * `"$PARTICIPANT is requesting remote control of your screen."`（`$PARTICIPANT` 正在请求远程控制您的屏幕。——攻击者将显示名设为 `"Zoom"` 以冒充原生系统通知）

#### 阶段 3：远控接管与加密资产窃取

* **行为序列与强迫交互**：
  1. 一旦受害者批准远程控制且本地 Zoom 客户端持有 macOS 辅助功能（Accessibility）TCC 权限，攻击者即可全面接管目标计算机。
  2. 攻击者借远控通道在宿主机上部署恶意软件、窃取敏感资料或直接转移加密货币资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **权限滥用与认知缝隙**：该攻击不依赖软件漏洞，而是将 Zoom 合法远程控制能力与界面主体伪造相结合；由于提示文案未清晰传达整机接管后果，即便安全从业者在真实业务沟通压力下亦易误触批准。
* **分层技术缓解体系**：Trail of Bits 提出以系统级强制策略取代单纯人工警惕——（1）部署不可被普通用户移除的 MDM PPPC 配置描述文件，基于官方代码签名显式拒绝 Zoom 的辅助功能权限，在保留正常视频会议功能的同时禁用远控；（2）结合周期性 TCC 权限核查与自动重置机制清理历史残留授权并输出告警日志；（3）在高敏场景下优先使用基于浏览器沙箱的会议工具（如 Google Meet）或定期卸载本地 Zoom 客户端。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trail of Bits (2025-04-17) — Mitigating ELUSIVE COMET Zoom Remote Control Attacks](https://blog.trailofbits.com/2025/04/17/mitigating-elusive-comet-zoom-remote-control-attacks)
