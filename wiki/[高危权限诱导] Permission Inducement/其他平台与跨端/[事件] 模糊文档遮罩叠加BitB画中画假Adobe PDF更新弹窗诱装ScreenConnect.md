# [事件] 模糊文档遮罩叠加BitB画中画假Adobe PDF更新弹窗诱装ScreenConnect

* **攻击类型**：高危权限诱导 · 假验证码（CAPTCHA）跳转 + 模糊文档遮罩页 + 浏览器画中画（BitB）仿冒 `get.adobe.com` 诱装流氓远程监控与管理（RMM）工具 `ScreenConnect`（并关联 FUD 批处理加载器变体）
* **活跃时间与地区**：2026 年 8 月 25 日与 8 月 31 日由 Huntress SOC 捕获两起关联事件，关联恶意加载器实样捕获于 2026 年 11 月 24 日 · 全球企业与个人 Windows 终端 · Huntress 公开披露两起独立企业终端入侵事件（均部署双实例流氓 `ScreenConnect` 客户端及隐藏光标防御规避工具，具体总受害数未披露）
* **涉事软件与样本**：
  * **假冒品牌与递送渠道**：仿冒 `Adobe Acrobat` / `Adobe PDF Reader`（及高仿官网子域 `get.adobe.com`）；事件 1 经 Gmail 钓鱼邮件投递，事件 2 经 `AT&T Office@Hand (RingCentral)` 企业统一通信消息投递。
  * **钓鱼着陆与载荷托管域名**：`https[://]adoube[.]vu/2a8ed9baefcd`、`https[://]adoube[.]vu/filedocacess/file.html`、`hosthiifran[.]screenconnect[.]com/Bin/ScreenConnect.ClientSetup.exe?e=Access&y=Guest&c=olojoaje&c=&c=&c=&c=&c=&c=&c=`、`selectstructure[.]com[.]au/freedom/adobedocument.html`、`victory[.]mkc1[.]digitaloceanspaces[.]com/Adbrdb/AdbRdBkUpsStUp.msi`、`hxxps[://]wir[.]consultingics[.]com/Bin/ScreenConnect.ClientSetup.msi?e=Access&y=Guest&c=GOODVIBE&c=&c=&c=&c=&c=&c=&c=`、`scx[.]illuminantgroup[.]net`；关联实样加载器双通道为 `https://multimedia-penetration-gba-perry.trycloudflare.com/d/76029ad983ad/Install_Adobe_PDF_setup.msi` 与仿冒币安 Workers `https://real.binace-com-e46.workers.dev/d/76029ad983ad/Install_Adobe_PDF_setup.msi`。
  * **RMM 中继与 C2 基础设施**：`instance-uxh86b-relay[.]screenconnect[.]com`、`144.172.115[.]59:8041`、`relay[.]goldenmelon[.]us`、`relay[.]illuminantgroup[.]net`。
  * **恶意/滥用文件与哈希**：
    * 事件 1：`ScreenConnect.ClientSetup.exe`（`41d2097e8ac636a478aa011e12128c03b3b9bb3c8efca43d3c4f214ac8b1f07b`）、`ScreenConnect Client (9c1aea531ba4c511)`（`9f5910d69a4fbc56ff1854e7e0df3199fbfddd7fe6b374f7d816fa6ae70ef991`）、`ScreenConnect Client (7c1d255d0efefde6)`（`f048400c23add8c75abe189393d33c873c02c74eeaf43d47b950c8d643763b35`）、`HideCursor.exe`（`fc96a04c615847f0fb1391f04d9d1aac7f78ddfb7d459168df0a4172b98354e2`）。
    * 事件 2：`AdbRdBkUpsStUp.msi`（IOC 表亦作 `AdbRd_BkUps_StUp.msi`）、`ScreenConnect Client (d751818fd46e5ca9)`、`patch.msi`（Defender 命令行检出为 `Trojan:Win32/Commando.A!ml`）、`ScreenConnect Client (c19e38a20f1ba492)`、`HideUL.exe`。
    * 关联本地恶意实样（家族 `ConnectWise-FUDLoader-BAT`）：`Install_Adobe_PDF_loader.bat`（SHA-256 `10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e`，内部校验目标 `Install_Adobe_PDF_setup.msi` SHA-256 `b3204b13cb5f561ecd44abf614b4de2afbc922122a3422d23fe7a6e123da25c4`）；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/ConnectWise-FUDLoader-BAT_10a39f744793_10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/ConnectWise-FUDLoader-BAT_10a39f7447935873.bat`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：邮件 / 通信工具钓鱼投递与假“安全访问”验证跳转

* **行为序列与强迫交互**：
  1. **事件 1（2026 年 8 月 25 日）**：受害者在 Gmail 中收到含恶意链接的钓鱼邮件并点击，浏览器跳转至仿冒域 `https[://]adoube[.]vu/2a8ed9baefcd`。该页面呈现伪造的 `"Safe access"` 浏览器安全检查界面，诱导用户完成点击交互以推进假验证码（fake CAPTCHA）流程。
  2. **事件 2（2026 年 8 月 31 日）**：攻击者借助合法企业通信平台 `AT&T Office@Hand (RingCentral)` 发送含恶意链接的邮件/消息；受害者点击后直接进入 `selectstructure[.]com[.]au/freedom/adobedocument.html`。
* **真实诱骗原话 / 界面文案**：

> **【事件 1 假安全验证着陆页文案（`adoube[.]vu/2a8ed9baefcd`）】**
> * `"Safe access"`（直译：「安全访问」）
> * `"confirm your browser to continue securely"`（直译：「确认您的浏览器以安全地继续」）

#### 阶段 2：模糊文档遮罩诱导更新 PDF 阅读器

* **行为序列与强迫交互**：
  1. **事件 1** 中受害者通过假验证后被重定向至 `https[://]adoube[.]vu/filedocacess/file.html`；**事件 2** 直接加载 `selectstructure[.]com[.]au/freedom/adobedocument.html`（二者采用完全相同的钓鱼模板）。
  2. 页面背景渲染出多份**被刻意模糊化处理的文档预览图**，上方叠加弹窗提示，声称必须下载或更新 `"Adobe PDF Reader"` 才能正常查看这些受保护文件，并给出醒目的 `"View Files"` 操作按钮。
* **真实诱骗原话 / 界面文案**：

> **【模糊文档遮罩页按钮与提示文案（`file.html` / `adobedocument.html`）】**
> * `"View Files"`（直译：「查看文件」）
>
> **【原文转述话术】**
> * 模糊文件预览背景上方叠加弹窗提示：告知受害者需要更新或下载 `"Adobe PDF Reader"`（通过 Adobe Acrobat 查看文件）才能浏览页面中的文件。

#### 阶段 3：弹出 BitB 画中画高仿 `get.adobe.com` 引导下载运行安装器

* **行为序列与强迫交互**：
  1. 受害者点击 `"View Files"` 按钮后，网页通过 HTML/CSS/JavaScript 在当前页面 DOM 内直接绘制出一个完整的**画中画伪造浏览器窗口（Browser-in-the-Browser, BitB）**——内含真实感极强的地址栏、挂锁图标、站点 favicon 与界面排版，其中伪造地址栏赫然显示 Adobe 官方合法子域名 `get.adobe.com`。
  2. 该 BitB 页面指导受害者下载 `"Acrobat Reader"`，随后打开本地 `Downloads`（下载）文件夹并双击所下载的安装文件以启动“PDF Reader 更新/安装”。
  3. 实际上，**事件 1** 从 `hosthiifran[.]screenconnect[.]com` 下载的是 `ScreenConnect.ClientSetup.exe`；**事件 2** 从 `victory[.]mkc1[.]digitaloceanspaces[.]com/Adbrdb/AdbRdBkUpsStUp.msi` 下载的是伪装成 Adobe Reader 更新包的 `AdbRdBkUpsStUp.msi`。
  4. **关联 UAC 提权加载器变体（`Install_Adobe_PDF_loader.bat`，2026-11-24）**：若受害者运行的是批处理加载器，脚本会以终端提示要求用户同意 Windows UAC 提权弹窗（`Start-Process '%~f0' -Verb RunAs`），并在获得管理员权限后抢先执行防御致盲。
* **真实诱骗原话 / 界面文案**：

> **【BitB 伪造浏览器窗口地址栏与品牌文案（事件 1 & 事件 2）】**
> * `"get.adobe.com"`（BitB 伪造地址栏中展示的官方子域 URL）
> * `"Acrobat Reader"` / `"Adobe PDF Reader"`
>
> **【关联 BAT 加载器 UAC 提权引导文案（`Install_Adobe_PDF_loader.bat`）】**
> * `"[*] Administrator rights required - re-launching, please accept the prompt..."`（直译：「[*] 需要管理员权限 - 正在重新启动，请接受提示……」——诱导点击 UAC「是/Yes」）
> * `"[+] Package verified, installing..."`（直译：「[+] 安装包校验通过，正在安装……」）
>
> **【原文转述话术】**
> * BitB 伪造 `get.adobe.com` 页面指示受害者下载 `"Acrobat Reader"`，进入 `Downloads` 文件夹并双击下载的 PDF Reader 安装包以启动安装。

#### 阶段 4：双实例 ScreenConnect 级联驻留与光标隐藏防御规避

* **行为序列与强迫交互**：
  1. **事件 1 执行链**：
     * 双击 `ScreenConnect.ClientSetup.exe` 后，安装首个流氓实例 `ScreenConnect Client (9c1aea531ba4c511)`，利用合法的 ScreenConnect 试用中继域 `instance-uxh86b-relay[.]screenconnect[.]com` 建立连接以降低检测告警。
     * 随后该客户端通过原生 `cmd.exe` 与 `curl` 拉取并安装第二个实例 `ScreenConnect Client (7c1d255d0efefde6)`，直连攻击者控制的 IP `144.172.115[.]59:8041`；两个客户端均注册持久化 Windows 服务以建立冗余远控通道。
     * 攻击者通过第二个 ScreenConnect 会话释放并运行 `HideCursor.exe`（位于 `C:\Users\REDACTED\Documents\ScreenConnect\Temp\HideCursor.exe`），隐藏屏幕上的光标与交互痕迹以便后台隐蔽操作。
  2. **事件 2 执行链**：
     * 运行 `AdbRdBkUpsStUp.msi` 后先部署 `ScreenConnect Client (d751818fd46e5ca9)` 连接 `relay[.]goldenmelon[.]us`。
     * 该客户端同样调用 `cmd.exe` + `curl` 从 `hxxps[://]wir[.]consultingics[.]com/Bin/ScreenConnect.ClientSetup.msi?e=Access&y=Guest&c=GOODVIBE&c=&c=&c=&c=&c=&c=&c=` 下载 `patch.msi`，进而从 `scx[.]illuminantgroup[.]net` 安装第二个冗余客户端 `ScreenConnect Client (c19e38a20f1ba492)`（连接 `relay[.]illuminantgroup[.]net`）。尽管 Microsoft Defender 对 `patch.msi` 相关命令行检出 `Trojan:Win32/Commando.A!ml` 并尝试处置，但未能阻断执行，第二个客户端仍完成部署。
     * 攻击者随后执行 `HideUL.exe` 隐藏或抑制屏幕光标活动，直至 Huntress SOC 介入终止威胁。
  3. **关联 FUD 加载器落地链（`Install_Adobe_PDF_loader.bat`）**：取得管理员权限后，脚本先通过 `Add-MpPreference` 将目标 MSI、`svchost.exe`、`GoogleUpdateSetup` 目录及 `%ProgramFiles%\ScreenConnect Client (146d1b1b960c9313)` 加入 Defender 排除列表，再经主备云隧道拉取 10,260,480 字节的 `Install_Adobe_PDF_setup.msi`，校验 SHA-256 与移除 MOTW 标记（`Unblock-File`）后调用 `msiexec.exe /i ... /qn /norestart` 静默驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Browser-in-the-Browser（BitB）前端欺骗机制**：通过页面内 HTML/CSS/JavaScript 渲染完整浏览器外框（地址栏、锁形安全图标、favicon 及窗口控件）展示 `get.adobe.com`，规避用户常规检查地址栏域名的安全习惯；由于其本质仍属于宿主网页 DOM 元素，无法拖出浏览器主窗体视口边界。
* **多实例 RMM 冗余与交互痕量隐藏**：两起实战事件均采用“先由试用中继或独立托管域落地首个 ScreenConnect，再用 `cmd.exe` + `curl` 拉取第二个直连 IP 或自建中继域的 ScreenConnect 服务”策略，确保即便单实例被安全软件（如 Defender 告警 `Trojan:Win32/Commando.A!ml`）清除，另一条持久化远控通道仍存活；同时辅以 `HideCursor.exe` / `HideUL.exe` 消除用户桌面上的光标移动异常。
* **关联 FUD 批处理加载器（`Install_Adobe_PDF_loader.bat`，3,210 字节）实测逆向特征**：
  * **FUD 构建器配置头**：脚本前部声明伪装厂商名与功能开关变量（`FUD_VENDOR=GoogleUpdateSetup`、`FUD_SESSION_ESCAPE=1`、`FUD_HIDE_DROP=1`、`FUD_VERIFY_DROP=1`、`FUD_COPY_SELF=1`、`FUD_STAMP_ID=1`）。
  * **落盘前 Defender 致盲**：在下载任何文件前执行两轮 PowerShell `Add-MpPreference` 排除，覆盖 `%TEMP%\Install_Adobe_PDF_setup.msi`、`%TEMP%\svchost.exe`、`%LOCALAPPDATA%\GoogleUpdateSetup`、`%APPDATA%\GoogleUpdateSetup`、`%ProgramFiles%\ScreenConnect Client (146d1b1b960c9313)` 等路径及 `Install_Adobe_PDF_setup.msi`、`svchost.exe`、`msiexec.exe` 进程。
  * **双云通道与防蜜罐校验**：主通道采用 `trycloudflare.com` 临时隧道（`multimedia-penetration-gba-perry.trycloudflare.com`），备通道采用拼写仿冒币安的 Cloudflare Workers（`real.binace-com-e46.workers.dev`）；下载后硬编码比对精确文件字节数（`WANT=10260480`）与 SHA-256（`b3204b13cb5f561ecd44abf614b4de2afbc922122a3422d23fe7a6e123da25c4`），并调用 `Unblock-File` 剥离 Mark-of-the-Web（MOTW）安全区标记后静默安装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Huntress: Phishing Serves Browser-in-the-Browser Pages & Rogue RMM](https://www.huntress.com/blog/phishing-bitb-rmm-attacks)
* **真实下载样本**：
  * 关联本地样本报告：[Windows_202611_ConnectWise_FUDLoader_DualCloudflareTunnelWorkers_PreLandingDefenderExcl_BAT_10a39f74.md](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/samples/[sample]%20Windows_202611_ConnectWise_FUDLoader_DualCloudflareTunnelWorkers_PreLandingDefenderExcl_BAT_10a39f74.md)
  * 完整 SHA-256：`10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/ConnectWise-FUDLoader-BAT_10a39f744793_10a39f74479358733c65ec9781dbaa54c8912dc9bd5a4ae47353ca3dfec5058e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/ConnectWise-FUDLoader-BAT_10a39f7447935873.bat`
