# [事件] DriveSurge劫持数千网站弹出假Chrome报错更新页诱导ClickFix

* **攻击类型**：ClickFix 命令诱导与 FakeUpdates 路过式投毒 · 规模化初始访问代理（IAB / PPI 模式）
* **活跃时间与地区**：2025-09-13（zTDS 基础设施起始活跃记录）至 2026-05-30（域名集中注册自 2026-04-08 起，Silent Push 于 2026-05-30 公开披露；关联本地实样捕获于 2026-07-20）· 全球范围（广泛波及中小企业、专业服务、医疗机构及普通个人访客）· 定量指标：劫持数千家高信誉合法网站（`t.js?site=` 注入特征检索出 **12,817** 条结果，`t.<12位哈希>.js` 特征检索出 **10,209** 条结果）；共锁定 82 个独立恶意注入域名及 90 个基础设施主机名（39 个去重根域，含 7 个尚未激活的预备武器化域名）；假更新模块可按访客浏览器动态仿冒 **11 类主流浏览器加“其他”共 12 套更新页面**。
* **涉事软件与样本**：
  * **威胁团伙与基础设施**：`DriveSurge`（专业化 IAB / 按装机量分成 PPI 运营）；开源流量分发系统 `zTDS v1.0.3`（`ztds[.]info`）；俄语广告分发系统 ADS（`banerpanel[.]live`、`banner-js[.]php`）。
  * **仿冒浏览器与诱饵主题**：Google Chrome、Mozilla Firefox、Microsoft Edge、Safari、Opera、Brave、Yandex、Vivaldi、Samsung Internet、UC Browser 及“Other”浏览器假更新弹窗与 ClickFix 报错/假人机校验页面。
  * **核心域名与服务器基础设施**：注入域 `beacontrace[.]bond`、`darkledger[.]cfd`、`primetrace[.]cfd`、`coregaze[.]icu`、`webgleam[.]info`、`cptoptious[.]com`、`newtdsone[.]shop`、`captioto[.]com`、`check[.]first-node[.]rocks`、`testio[.]ecartdev[.]com`（C2/开发目录含 `/login.php`、`/includes`、`/assets/snippets/droppers/terminal_ps1_downloader/content.ps1`）、`banerpanel[.]live`；7 个预备 `.icu` 域（`brightson[.]icu`、`coverlink[.]icu`、`datumprobe[.]icu`、`eraggifts[.]icu`、`keyview[.]icu`、`traceglimpse[.]icu`、`tracekey[.]icu`，经 `NiceNIC` 注册、NS `ns1.erans[.]ru`、AS203273/AS210644、邮箱 `thiagorivera197151[@]ycyfugihih[.]cfd` / `tempmail[.]so`）；被黑站点示例 `jclforwarding[.]com`、`sitaramhospital[.]com`、`kafhomehealthcare[.]com`、`maplewebstudio[.]ca`；载荷服务器及 C2 IP `91.92.240[.]127`、`46.226.166[.]57`、`147.45.42[.]200`、macOS C2 `147.45.42[.]205:8133`。
  * **报告与本地实样哈希（SHA-256）**：伪造 Firefox 更新包（内含 `Browser Update[.]exe` 及多枚 DLL）`90aecb370dfb1a99a1f7de0a9c6842ab1b664521fddea16b0ec9a91f322646fc`；macOS 二阶段载荷 `7aa15de93cf85729ddf970e8d7897f69ece3ca29608f73e784a9ba40c9cea18d`、`8ecc7108cd679316bf5900e84f19b256dc399902cdede646493f502ac872cc1a`、`e1ce4e6222396a58d13dddfe64c1dd21f1632bcbe11d1867d44bab4fc646883a`；关联本地实样 `ClickFix-ChromeVuln`（`index(2).html`，40,379 字节，外链 `panychurasc0[.]com/ORIGINAL/13[.]exe` 并落盘伪装为 `ChromeSetup.exe`）`d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：劫持数千高信誉网站并利用 zTDS 过滤真实访客

* **行为序列与强迫交互**：
  1. `DriveSurge` 入侵数千家正常运营的中小企业、医疗及专业服务网站，在前端秘密注入外链恶意 JS（如 `t.js?site=<32位十六进制站点标识>`、`t.<12位SHA256前缀>.js`、`ext(-b).<12位哈希>.js` 或 Base64 编码的 `jsrepo?rnd=`）。
  2. 注入脚本首先避开安全管理员与分析爬虫：例如显式检验 Cookie 不含 `wordpress_logged_in_` 才在非管理员访客端激活，并通过故障转移数组轮询多台 `zTDS v1.0.3` 分流服务器；同时利用 `blacklist_asn.dat`、`blacklist_ip.dat`、`signature_ua.txt` 与 `banner-js[.]php` 行为信任评分排除沙箱与爬虫，仅对真实住宅 IP 访客放行恶意弹窗或赌场广告。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段前端可见诱骗文本（该阶段完全在后台静默完成分流与环境校验）。

![阶段 1 实景（报告原图）：Silent Push 检索 `t.js?site=[32位十六进制]` 外链注入特征匹配 12,817 条被入侵网站记录](../assets/report_screenshots/p4_cf/www-silentpush-com-86fcd3eb7d_09d6368b.png)

![阶段 1 实景（报告原图）：Silent Push 检索 `t.[12位SHA256].js` 命名注入特征匹配 10,209 条被入侵网站记录](../assets/report_screenshots/p4_cf/www-silentpush-com-86fcd3eb7d_4211ebac.png)

#### 阶段 2：按终端与浏览器指纹弹出假更新或严重漏洞警告页

* **行为序列与强迫交互**：
  1. **FakeUpdates 路径（11+1 类浏览器仿冒）**：对通过 `zTDS` 校验的访客，脚本识别其 `User-Agent` 并投递高度逼真的对应浏览器更新页（如在被黑站点 `jclforwarding[.]com` 由 `check[.]first-node[.]rocks` 弹出 Firefox 假更新，诱导下载含 `Browser Update[.]exe` 与多枚 DLL 的 ZIP 包）。
  2. **ClickFix 漏洞与人机验证路径**：在针对 macOS 的 `ext-b...js` 样本中，脚本严格筛选桌面端 `Macintosh` 且排除多点触控移动设备（`iPad`/`iPhone`），随后呈现在终端粘贴执行指令的假人机验证窗；而在关联本地实样 `d12447bc`（`ClickFix-ChromeVuln`）中，页面高仿 Google Chrome 安全中心，引用 CVE-2024-0519 漏洞说明与红色闪烁警报诱导点击「立即更新 Chrome」，随后弹出“安全验证”模态窗并在点击 1 秒后故意显示“网络错误”。
* **真实诱骗原话 / 界面文案**：

> **【关联本地实样 `d12447bc` 假 Chrome 漏洞警报与报错文案】**
> * `"Critical Security Alert / Chrome Security Update Required"`（“严重安全警报 / 需要更新 Chrome 安全补丁”）
> * `"A critical vulnerability has been discovered in your Chrome browser. Update immediately to protect your data and ensure safe browsing."`（“在您的 Chrome 浏览器中发现严重漏洞。请立即更新以保护您的数据并确保安全浏览。”）
> * `"Update Chrome Now"` / `"Security Verification Required"` / `"I'm not a robot"`（“立即更新 Chrome” / “需要安全验证” / “我不是机器人”）
> * `"Network error, please follow the current steps to fix this:"`（“网络错误，请按照当前步骤修复：”）
>
> **【原文转述话术】**
> * Silent Push 披露的 `FakeUpdates` 与 `ClickFix` 诱饵话术：分别向访客声称其使用的 Chrome、Firefox、Edge、Safari 等浏览器必须下载安装安全更新，或展示虚假报错信息要求将一段“修复指令”复制粘贴至系统终端或 PowerShell 窗口中运行。

#### 阶段 3：静默覆写剪贴板并诱导按键/终端粘贴执行

* **行为序列与强迫交互**：
  1. 在 `DriveSurge` macOS `ClickFix` 载荷中，当受害者点击假「I'm not a robot」复选框时，页面调用 `e.preventDefault()` 拦截默认交互并借助 `navigator.clipboard.writeText()` 静默写入 Base64 编码的 Shell 管道命令，同时弹出指导框诱导用户打开 `Spotlight` 与 `Terminal` 按 `⌘ + V` 粘贴运行。
  2. 在 Windows `ClickFix` 与本地实样 `d12447bc` 中，页面展示带有键盘按键动画的三步引导，促使受害者按 `Win + R`、`Ctrl + V` 与 `Enter` 执行剪贴板命令，而用户粘贴时表面仅能看到带有随机验证 ID 的“我不是机器人”文本片段。
* **真实诱骗原话 / 界面文案**：

> **【Silent Push 披露 macOS ClickFix 剪贴板伪装验证文本】**
> * `"I am not a robot - reCAPTCHA Verification ID: ${verificationId}"`（“我不是机器人 - reCAPTCHA 验证编号：${verificationId}”）
>
> **【关联本地实样 `d12447bc` 三步快捷键诱导文案】**
> * `"1. Press Win + R"`（“1. 按 Win + R”）
> * `"2. Press CTRL + V"`（“2. 按 CTRL + V”）
> * `"3. Press Enter"`（“3. 按 Enter”）

#### 阶段 4：下游多端载荷拉取、自毁清理与 PPI 商业变现

* **行为序列与强迫交互**：
  1. **macOS 链**：终端粘贴执行后，脚本切入 `/tmp` 目录静默下载 `46[.]226[.]166[.]57` 或 `147[.]45[.]42[.]200` 托管的二进制载荷并执行，随后立即删除临时脚本清除落地痕迹，最终回连至 C2 `147[.]45[.]42[.]205:8133`。
  2. **Windows 链**：ClickFix 或 FakeUpdates 分别从 `91.92.240[.]127`、载荷服务器 `/assets/snippets/droppers/terminal_ps1_downloader/content.ps1` 或关联实样外链 `panychurasc0[.]com/ORIGINAL/13[.]exe` 下载落盘（实样伪装为临时目录下的 `ChromeSetup.exe` 并立即启动），由 `DriveSurge` 按每次有效装机向恶意软件买方结算（PPI 模式）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **SHA-256 前缀自命名与同步故障转移加载（Silent Push 发现）**：
  * 注入脚本除常规 `t.js?site=<32位hex>` 外，采用自身文件 SHA-256 哈希前 12 位直接构造文件名（`t.<12hex>.js` / `ext-b.<12hex>.js`）；载荷注入代码在检测非 WordPress 登录态后，对 Base64 编码的备选域名列表执行索引拼接并采用同步 XHR 依次重试（失败即递归切换下一个备用域），动态创建 `<script>` 节点注入执行。
* **跨平台精准环境隔离与静默剪贴板封装**：
  * macOS 分支不仅校验 `/Macintosh/i` 用户代理，还结合 `navigator.maxTouchPoints > 1` 剔除伪报桌面 UA 的 iPad/iPhone 设备，确保 Spotlight/Terminal 诱导文本与系统环境完全匹配；本地实样 `d12447bc` 则将待投递命令行同时绑定至 CSS 自定义属性与 JS 常量中，借助 1 秒加载动画切换“网络错误”掩盖意图。
* **防御缓解要点**：建议从「Web 入口与基础设施拦截、CMS 加固、终端执行审计」三类父类控制实施防御：在出站网关侧封禁 `.icu` / `NiceNIC` 关联恶意基础设施及 `t.js?site=`、`jsrepo?rnd=` 异常外链请求；对 WordPress 等站点实施定期完整文件校验与管理员行为审计以清除隐蔽注入；在浏览器及终端侧拦截宣称“系统/浏览器紧急更新”却调用 `navigator.clipboard.writeText()` 后由运行框或终端拉起异常下载的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Meet DriveSurge: A New Threat Actor Using ClickFix and Fake Update Drive-By Attacks in Thousands of Compromised Sites - Silent Push](https://www.silentpush.com/blog/drivesurge)
  * [ClickFix: The Social Engineering Technique Hackers Use to Manipulate Victims - Group-IB](https://www.group-ib.com/blog/clickfix-the-social-engineering-technique-hackers-use-to-manipulate-victims)
* **真实下载样本**：
  * 本地实样（`ClickFix-ChromeVuln` `index(2).html`，SHA-256：`d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693`）：本地总库 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-ChromeVuln_d12447bc79fd_d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.zip`、`payloads/ClickFix-ChromeVuln_d12447bc79fd6fe4.html` | 解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] ClickFix_ChromeCriticalVuln_d12447bc.md`
