# [事件] SocGholish FakeUpdates挂马假浏览器更新遭终局行动清理近1.5万站点

* **攻击类型**：高危权限与执行诱导 · 合法网站挂马（Web Inject）+ 假浏览器安全更新弹窗诱导执行脚本（初始访问与勒索软件分发 MaaS）
* **活跃时间与地区**：自 2018 年起持续活跃（Proofpoint 追踪为 `TA569`，Trend Micro 追踪其对接 RansomHub 的入侵集合为 `Water Scylla`） → 2025 年初在欧美及亚太高频活跃（美、日、台检出居前，政务、金融与咨询业首当其冲） → 2026 年 6 月 18 日国际联合执法“终局行动”（Operation Endgame，荷兰 NHCTU、加拿大 RCMP、美国 FBI、德国 BKA 及欧洲刑警组织 Europol 协同）开展联合打击 · 全球波及数千至上万被黑合法站点（含日均百万访客级媒体、零售、医疗、教育、法律与地产网站） · 执法行动共捣毁全球 100 余台服务器与域名，并清理修复 14,971 个被入侵网站；2025 年初 Trend Micro 另追踪到至少 2,779 个站点重定向至三大主力 TDS 域名（`blackshelter[.]org` 1,297 站、`rednosehorse[.]com` 932 站、`newgoodfoodmarket[.]com` 550 站），以及 18 个活跃 SocGholish C2 与 22 个 RansomHub 关联 Python 后门 C2 IP（美国 20 个、荷兰与德国共 2 个）
* **涉事软件与样本**：恶意家族 `SocGholish`（别名 `FakeUpdates`）、一阶段载荷 `GhoLoader`（如客户端生成的 `Google Launcher.js` 或 ZIP 内嵌 JS）、Python 代理后门 `pypa.py`、截屏工具 `NIRCMD`；关联威胁团伙 `TA569` / `Water Scylla`（公开报告关联俄罗斯犯罪组织 `Evil Corp`）、流量分发伙伴 `TA2726`（恶意 `Keitaro TDS`）与自营 `ParrotTDS`；下游勒索软件家族 `RansomHub`（历史曾关联 `WastedLocker`、`LockBit`），同源 macOS 流量另分流至 `TA2727` ClickFix 投递 `FrigidStealer`；已披露关联恶意域名包括 `platform[.]exathomeswebuyarizona[.]com`、`js-new[.]newtoyourgame[.]com`、`blackshelter[.]org`、`rednosehorse[.]com`、`newgoodfoodmarket[.]com`（原文未披露样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法网站挂马、反向代理与 TDS 精准筛选引流

* **行为序列与强迫交互**：
  1. 攻击者利用凭据复用、密码喷洒、CMS（尤其是 WordPress）及过时插件/主题漏洞入侵高流量合法网站，并植入伪装成正常组件的隐藏式伪造 CMS 插件或站外 PHP 后门以维持持久化。
  2. 访客通过自然浏览或正常邮件中的合法链接访问被黑站点时，站点以反向代理形态向 `<head>` 动态注入高度混淆的 JavaScript，经 `TA2726` 运营的恶意 `Keitaro TDS` 或自营 `ParrotTDS` 按国家地区、操作系统与浏览器类型分流：Windows 访客（美/加/澳/英/荷）进入 SocGholish 链路，macOS 访客（美/英）则被导流至 `TA2727` ClickFix 与 `FrigidStealer`。
  3. 首阶段脚本对访客浏览器进行严格反分析筛选，校验其非自动化爬虫/沙箱、未打开开发者工具（DevTools）、非 WordPress 管理员且未曾访问过假更新页，并要求监测到至少 10 次真实鼠标移动后才触发诱骗界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：TA2726 被黑网站响应中动态注入 TA569 SocGholish 脚本片段（2026年6月）](../../assets/report_screenshots/p1_perm/www-proofpoint-com-5b355e55da_5e36eeeb.png)

#### 阶段 2：全屏伪造浏览器更新页与隐藏 `blob:` 载荷诱导下载

* **行为序列与强迫交互**：
  1. 访客通过环境校验与鼠标移动门限后，恶意脚本直接覆写整个合法网页内容，渲染高仿 Google Chrome（或 Edge）官方风格的全屏过期更新告警页面，以保障浏览器“流畅且安全运行”为借口催促更新。
  2. 当受害者点击醒目的绿色「Update Chrome」按钮时，页面通过跨帧 `postMessage` 通知由 `data:` URI 加载的隐藏 `iframe`，由其向 `TA569` C2 拉取 Base64 编码的一阶段载荷，并在客户端本地通过 `URL.createObjectURL()` 拼装为 `blob:` 下载链接交付 `Google Launcher.js`（或传统变种中的伪装更新 ZIP 包），绕过常规网络侧文件下载监测与简单沙箱自动点击。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Chrome 浏览器更新落地页文案】**
> * `"You are using an older version of Chrome"`（你正在使用旧版 Chrome）
> * `"Update now to keep your Chrome browser running smoothly and securely."`（立即更新以保持你的 Chrome 浏览器流畅且安全运行。）
> * `"Your download will begin automatically. If not, click here:"`（你的下载将自动开始。如未开始，请点击此处：）
> * `"Update Chrome"`（更新 Chrome）

![阶段 2 实景（报告原图）：TA569 全屏伪造 Google Chrome 浏览器更新落地页与诱骗下载按钮（2026年5月）](../../assets/report_screenshots/p1_perm/www-proofpoint-com-5b355e55da_78e7da76.png)

#### 阶段 3：诱导双击执行脚本与初始内网环境侦察

* **行为序列与强迫交互**：
  1. 受害者误信浏览器更新提示，解压/双击下载的 JavaScript 文件（`Google Launcher.js` 或 ZIP 内脚本），触发 Windows 脚本宿主（`wscript.exe`）直接执行混淆后的 `SocGholish` / `GhoLoader` 一阶段加载器。
  2. 加载器自动采集主机基础环境信息并回传 C2，随后按 C2 下发任务执行自动化与手工组合侦察：枚举 Active Directory 域控与服务器列表、域账户及信任关系、本地管理员与网络共享配置、Wi-Fi 凭据与邮件签名目录，并下载运行 `NIRCMD` 截取受害者桌面画面回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：凭据收割、持久化后门部署与勒索软件初始访问交付

* **行为序列与强迫交互**：
  1. 攻击者通过 C2 任务定向窃取 Edge 与 Chrome 的登录数据库文件及本地加密密钥（`app_bound_encrypted_key`），并尝试从系统卷影副本提取系统凭据库文件以扩大权限。
  2. 为向 `RansomHub` 等勒索软件分支机构交付长期可控的企业内网入口，攻击者在主机安装 Python 运行环境并部署经混淆的代理后门（`pypa.py`），结合计划任务与远程端口转发 SSH 通道建立持久化隐蔽回连，随后利用窃取的合法凭据经 SMB 在企业内网横向移动，最终衔接勒索加密与数据勒索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **前端反沙箱与无直连痕迹投递架构**：`TA569` 2026 年演进形态结合了被黑站点反向代理（隐藏前端 `TA2726` 流量特征）、浏览器指纹与交互门控（检测 DevTools 与 10 次以上鼠标移动）以及隐藏 `data:` `iframe` 跨帧通信加 `blob:` 本地构造下载，使传统不完整处理跨帧消息的自动化沙箱和纯文件 URL 网关难以捕获原始恶意脚本。
* **JScript 混淆与 AMSI 规避设计**：一阶段 WSH 脚本采用多层级字符串变形与步长解码逻辑（如 Trend Micro 披露的按固定步长提取字符的辅助函数 `alfh`），动态还原 HTTP 通信对象的关键方法名以规避 Windows AMSI 静态内容扫描；同时将 C2 通信、临时文件读写后即删及命令执行拆分为模块化辅助函数，减少落地痕迹。
* **高韧性基础设施与后门演化**：SocGholish C2 广泛采用域名影射（Domain Shadowing），在被入侵高信誉域名下每周一次以上高频轮换恶意子域以规避信誉封禁；后续向 RansomHub 交付的 Python 代理客户端（`pypa.py`）则采用 `pyobfuscate` 混淆并改为硬编码 C2 端点，充当内网与外网双向中继跳板。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: Operation Endgame Disrupts SocGholish](https://www.proofpoint.com/us/blog/threat-insight/sayonara-socgholish-operation-endgame-disrupts-major-cybercrime-operation)
  * [Trend Micro: SocGholish Intrusion Techniques](https://www.trendmicro.com/ja_jp/research/25/c/socgholishs-intrusion-techniques-facilitate-distribution-of-rans.html)
