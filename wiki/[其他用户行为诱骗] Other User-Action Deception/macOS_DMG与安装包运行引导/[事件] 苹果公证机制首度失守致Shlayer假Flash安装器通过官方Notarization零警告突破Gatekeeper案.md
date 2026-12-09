# [事件] 苹果公证机制首度失守致Shlayer假Flash安装器通过官方Notarization零警告突破Gatekeeper案

* **攻击类型**：高危权限诱导 · 签名与公证绕过（伪装安装器与 Gatekeeper 信任滥用）
* **活跃时间与地区**：2020 年 8 月 31 日披露（Apple 于 2019 年全面推行应用公证要求） · 全球 macOS 用户（波及当时最新正式版 macOS 及尚未发布的 macOS Big Sur 测试版） · Kaspersky 将 Shlayer 列为 2019 年 Mac 平台最常见威胁（"most common threat"）；此为安全研究员首次发现在野恶意软件通过 Apple 官方公证，且首批载荷被吊销后攻击者很快再次提交并获得新一轮公证载荷
* **涉事软件与样本**：伪装载体为 Adobe Flash 安装器（Adobe Flash installer）；恶意家族为 Shlayer 广告软件（adware）；发现者为安全研究员 Peter Dantini 与 Patrick Wardle；涉事开发者账号、签名证书及已识别公证载荷已被 Apple 吊销与禁用（原文未披露具体包名、TeamID、域名及文件哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用官方公证与伪装投递

* **行为序列与强迫交互**：
  1. 攻击者将伪装成 Adobe Flash 安装器的 Shlayer 恶意载荷提交至 Apple 自动化公证（Notarization）审查系统，并成功绕过安全扫描获得官方公证批准。
  2. 攻击者依托长期活跃的假冒 Adobe Flash 安装分发活动，将该携带有效公证状态的恶意安装器投递给 macOS 用户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：零阻拦突破 Gatekeeper 防线

* **行为序列与强迫交互**：
  1. 与常规未公证假 Flash 样本打开即被系统阻止运行不同，受害者在 Mac 上打开该伪装安装器时，系统内置安全筛选组件 Gatekeeper 识别到其已通过 Apple 官方公证而直接放行。
  2. 该已公证恶意载荷可在当时最新版 macOS 及尚未正式发布的 macOS Big Sur 测试版上无阻碍执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内植入与加密网络流量拦截

* **行为序列与强迫交互**：
  1. Shlayer 载荷成功运行后，介入受害主机的网络通信链路，拦截受加密保护的网页流量（涵盖启用 HTTPS 的网站）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：网页广告篡改变现与对抗再生

* **行为序列与强迫交互**：
  1. Shlayer 将用户正常访问的网页与搜索结果替换为攻击者控制的广告内容，为幕后运营方牟取欺诈性广告收益。
  2. Patrick Wardle 向 Apple 通报后，Apple 吊销了已识别的公证载荷、禁用了对应开发者账号并撤销相关证书；但攻击者很快再次提交并获得新一轮已公证载荷以规避 macOS 安全机制，随后亦被 Apple 确认封堵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apple mistakenly notarized widely used Shlayer fake Flash malware to run on Macs](https://techcrunch.com/2020/08/31/apple-notarized-mac-malware)
