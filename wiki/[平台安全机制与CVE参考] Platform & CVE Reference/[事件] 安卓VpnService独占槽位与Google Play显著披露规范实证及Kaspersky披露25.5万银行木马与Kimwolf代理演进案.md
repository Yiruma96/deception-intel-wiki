# [事件] 安卓VpnService独占槽位与Google Play显著披露规范实证及Kaspersky披露25.5万银行木马与Kimwolf代理演进案

* **攻击类型**：高危网络权限边界与移动威胁演进实证 · Android `VpnService` 单槽位独占合规基准、侧载/固件木马及代理僵尸网络威胁
* **活跃时间与地区**：2025–2026 年 · 全球 Android 终端（Kaspersky 2025 移动威胁报告于 2026 年 3 月 4 日发布：全年在移动端拦截逾 1,400 万次恶意软件/广告软件/不受欢迎软件攻击，月均约 117 万次；银行木马攻击增长 1.5 倍，检出 255,090 个新银行木马安装包；`Gridinsoft Web Protection` Google Play 合规实证页更新于 2026 年 11 月 16 日，下载量 1K+）
* **涉事软件与样本**：
  * 合规 `VpnService` 对照基准应用：`Gridinsoft Web Protection`（包名 `com.gridinsoft.protection`，开发者 `Gridinsoft, LLC` / `Gridinsoft Canada Inc.`，Google Play 官方上架，要求 Android 10+，调用系统 `VpnService` 仅作 DNS 域名过滤）
  * 威胁家族与生态对照样本：**银行木马**（255,090 个新增安装包）、**Kimwolf**（针对 Android TV 电视盒的僵尸网络，将受感染家庭设备转化为代理节点）、**Triada**（通过篡改流行即时通讯应用分发的木马家族，居 Kaspersky 2025 威胁榜首）、**Keenadu**（出厂阶段即嵌入部分新设备固件的预装后门）；原文未披露具体恶意样本包名、域名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开放生态分发、短信钓鱼与预装固件触达

* **行为序列与强迫交互**：
  1. 在终端入口侧，攻击者利用 Android 开放侧载、部分地区第三方商店审核薄弱以及碎片化导致的未修补终端，通过伪造流行通讯软件修改版分发 **Triada** 等木马，并借助短信钓鱼（Smishing）、虚假快递通知、仿冒登录页与高额优惠诱饵引导用户访问钓鱼页或下载恶意应用。
  2. 在供应链与家庭物联网侧，**Keenadu** 后门在设备制造阶段即植入固件，开机前已具备操作系统级控制权；**Kimwolf** 则集中瞄准 Android TV 电视盒，将其纳入代理僵尸网络。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗原话（本案信源为 Google Play 合规 `VpnService` 披露实证与 2025–2026 移动端威胁综述）。

#### 阶段 2：前置显著披露规范与 `VpnService` 授权边界对照

* **行为序列与强迫交互**：
  1. Google Play 合规安全应用（以 `Gridinsoft Web Protection` 为例）在调用 Android 系统 VPN 权限确认框前，必须先清晰披露数据处理机制：说明应用利用 `VpnService` 检查来自浏览器与后台应用的系统 DNS 请求（经 HTTPS 向服务端核验信誉），明确告知其**不检查网页正文、不隐藏 IP 地址、不改变位置**，且支持一键开关。
  2. 相比之下，缺乏透明无日志政策、沿用已攻破旧协议（如 PPTP）或未说明流量流向的 VPN 应用，由于 VPN 节点可观测设备全部网络流量，极易形成流量记录泄露、被转售或中间人监控隐患。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体话术。

#### 阶段 3：Android 唯一 VPN 槽位独占与网络切换暴露窗口

* **行为序列与强迫交互**：
  1. Android 系统同一时间仅允许一个活跃 `VpnService` 占用全局 VPN 槽位，因此任何获得授权的 VPN 或本地 DNS 过滤工具均无法与另一款活跃 VPN 并行运行；此外，自带独立加密 DNS 的应用可绕过系统级 DNS 过滤。
  2. 移动端在 Wi-Fi 与蜂窝数据频繁切换或遭遇系统激进省电策略查杀后台进程时，若未在系统设置中开启「阻止未通过 VPN 的连接（Block connections without VPN）」及「无限制电池使用」，可能出现隧道中断窗口，导致真实 IP、明文流量或 DNS 解析直接泄漏至公共 Wi-Fi 与运营商 DNS。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧恶意载荷独立收割与网络层防护局限

* **行为序列与强迫交互**：
  1. 即使设备启用合法 VPN 加密传输，VPN 仅弥补不可控公共网络上的传输层暴露，无法检测或清除终端已安装的银行木马、侧载恶意程序或拦截短信钓鱼正文。
  2. 对于驻留于操作系统底层的 **Triada** 或 **Keenadu** 固件后门，其可在流量进入 VPN 隧道前即完成截获；而感染 **Kimwolf** 的家庭 Android TV 盒则在后台被持续利用为代理出口节点，凸显端侧应用源管控、Play Protect 扫描与网络层加密协同防护的必要性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Gridinsoft Web Protection: Android VpnService Prominent Disclosure, DNS Filtering & Single VPN Slot Mechanics - Google Play](https://play.google.com/store/apps/details?id=com.gridinsoft.protection&hl=en)
  * [VPN for Android in 2026: Evaluating DNS Leaks, Battery Persistence, 255K Banking Trojan Packages & Kimwolf Proxy Risks - CyberFence](https://www.cyberfenceplatform.com/blog/best-vpn-android-2026)
