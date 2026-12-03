# [事件] ErrTraffic 与 ClearFake 链上智能合约跨系统自适应 ClickFix 分发框架

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2026 · 全球被黑网站与电商站点（Windows / macOS / Android 三端自适应分流）
* **涉事软件与样本**：`ErrTraffic` v2–v3（Polygon 合约 `0x08207B087F61d7e95E441E15fd6d40BEfd6eD308`、组件 `mscoree.dll` `0ae0a7f118b80e4655b8b86bb421c151a8f17930e76e714b2fa199409f3af9ce`）、`ClearFake`（BSC 合约 `0xA1decFB75C8C0CA28C10517ce56B710baf727d2e`、载荷 `9c235a84d15087719e59c09f41d43e3574de4544d490aab619184a7d65b02910`）及 `РУБЛЁВКА TDS`（`elita.msi` `38e90affe37342ee36917cdc535fe9bf04589afa8430eb8d1ba1016adcfc1878`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 入侵正常企业官网或线上网店注入前端脚本，通过查询区块链智能合约（EtherHiding）动态拉取控制端地址，并用 `MutationObserver` 将网页正常文字实时篡改为乱码制造高达 58.8% 的修复点击率。 | **【故意制造字体乱码与崩溃弹窗】**<br>篡改正常正文为「Ã▒¤Ø█¿µЊЖФ╬Ξ░▓」并弹出缺字库渲染损坏警告，或弹出「Aw, Snap! Something went wrong while displaying this webpage.」 |
| **2. 诱导进入/下载** | 面板根据访客 User-Agent 与平台指纹签发一次性分流令牌（`os=win` / `os=mac` / `os=android`），在同一站点上为不同终端渲染原生风格修复向导。 | **【分操作系统定制终端诱导话术】**<br>Windows 端：「Press Win+X」→「Press I (opens Terminal)」<br>macOS 端：「Open Terminal application on your Mac (Applications > Utilities > Terminal)」 |
| **3. 端内强迫交互** | 桌面端点击「复制修复补丁」即静默写入剪贴板诱导粘贴进终端执行（或配合 35 秒倒计时伪 Cloudflare 验证页施压）；Android 手机访客则被自动切流至高仿 Chrome 更新落地页强制侧载银行木马 APK。 | — |
| **4. 盗刷/收割** | Windows 落地 `Vidar`、`SectopRAT`、`Psychedelic Stealer`（注册 Native Messaging 宿主窃取加密凭据）；macOS 落地 `AMOS`；Android 落地覆盖层银行木马。 | — |

### 汇聚信源与样本
* [Randy McEoin: ClearFake Malware Analysis Update (2024-05-07)](https://rmceoin.github.io/malware-analysis/2024/05/07/clearfake2.html)
* [Sekoia: Unveiling ErrTraffic — Inside a Growing ClickFix Malware Distribution Framework (2025/2026)](https://blog.sekoia.io/unveiling-errtraffic-inside-a-growing-clickfix-malware-distribution-framework)
* [Censys: ErrTraffic — Inside a GlitchFix Attack Panel (2025/2026)](https://censys.com/blog/errtraffic-inside-glitchfix-attack-panel/)
* [eSentire: ErrTraffic and Cruciferra Analysis (2025/2026)](https://www.esentire.com/blog/malware-as-a-service-cocktail-errtraffic-and-cruciferra-killing-your-edr-since-2025)
* [Trend Micro: Smart Contracts for C&C — How ClearFake Hid in Plain Sight on BSC Testnet (2026-05)](https://www.trendmicro.com/en_us/research/26/e/smart-contracts-for-command-and-control.html)
* [Securonix: The Psychedelic Stealer — When the CAPTCHA Is the Installer (2026)](https://connect.securonix.com/threat-research-intelligence-62/the-psychedelic-stealer-when-the-captcha-is-the-installer-582)
