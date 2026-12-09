# [事件] Android官方Insecure DNS Setup规范剖析自定义DNS绕过系统DoT与DoH3致本地VPN与网络层静默钓鱼重定向

* **攻击类型**：网络通信安全缺陷（OWASP MASVS-NETWORK: Network Communication）—— 不安全 DNS 配置（Insecure DNS Setup）绕过系统内置加密传输导致 DNS 欺骗与静默钓鱼重定向
* **活跃时间与地区**：2024-09 收录（Android Developers 官方安全风险规范，原文未标注具体发布日期；规范覆盖 Android 9 / API 28 及以上系统） · 全球 · 适用于自定义 DNS 传输或更改私人 DNS 配置的 Android 应用与终端（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：自定义 DNS 传输行为并绕过设备默认设置的 Android 应用、以及用户在 Android 9 及更高版本中配置的不可信私人 DNS（Private DNS）服务器；涉及系统机制包括 `DnsResolver`、DNS-over-TLS（DoT，SDK 28+ 引入）与 DNS-over-HTTP/3（DoH3，SDK 30+ 引入）；无特定恶意家族、包名、域名或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：绕过系统内置安全 DNS 默认配置

* **行为序列与强迫交互**：
  1. 在正常默认状态下，Android 自 SDK 28（Android 9）起提供 DNS-over-TLS（DoT）传输保护，并自 SDK 30 起进一步支持 DNS-over-HTTP/3（DoH3）。
  2. 当应用开发者自行定制应用程序的 DNS 传输行为以绕过设备默认安全策略，或者终端用户在 Android 9 及以上系统中自行指定非可信的私人 DNS（Private DNS）服务器时，端侧域名解析偏离了已知安全的 DNS 配置，从而暴露出“脆弱的 DNS 传输安全（Vulnerable DNS Transport Security）”风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：网络层发起 DNS 欺骗或缓存投毒

* **行为序列与强迫交互**：
  1. 处于网络路径中的恶意网络攻击者利用应用或设备缺乏加密/可信 DNS 保护的漏洞，针对目标解析请求实施 DNS 欺骗（DNS Spoofing）或 DNS 缓存投毒（DNS Cache Poisoning）。
  2. 攻击者篡改域名解析结果，将原本指向合法业务服务端的域名解析映射至由攻击者控制的恶意服务器地址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无感知静默重定向至受控恶意站点

* **行为序列与强迫交互**：
  1. 受影响的终端应用依据被投毒或欺骗的 DNS 解析结果建立连接，在不向用户弹出任何异常提醒、也不引起用户怀疑的情况下（discreetly / without notification），将用户流量静默重定向至攻击者控制的网站。
  2. 由于过程发生在底层解析与路由阶段，普通用户从界面外观上极难察觉访问目标已被调包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：钓鱼窃取个人身份信息或触发拒绝服务

* **行为序列与强迫交互**：
  1. 攻击者借助重定向后的恶意钓鱼站点，诱导受害者输入并窃取其个人身份信息（Personally Identifiable Information, PII）。
  2. 在其他攻击场景下，攻击者亦可利用虚假 DNS 解析阻断正常服务访问，对用户造成拒绝服务（Denial of Service）或持续实施无通知站点劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Insecure DNS Setup | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/bad-dns)
