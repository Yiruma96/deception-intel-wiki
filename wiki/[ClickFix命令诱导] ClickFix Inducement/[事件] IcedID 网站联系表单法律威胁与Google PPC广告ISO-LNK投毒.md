# [事件] IcedID 网站联系表单法律威胁与Google PPC广告ISO-LNK投毒

* **攻击类型**：双路径高隐蔽入口投毒（路径 A：滥用企业官网“Contact Us”联系表单发送虚假版权侵权法律恐吓邮件，借合法站点邮件流与需登录的 Google Sites 跳转投放 ZIP 内嵌混淆 JScript；路径 B：劫持 Google PPC 竞价广告与 Keitaro TDS 流量过滤，依托高仿软件官网投放 ZIP 内嵌恶意 MSI 与篡改导出表的合法 DLL 加载器）
* **活跃时间与地区**：2021 年 4 月（微软安全团队披露官网联系表单投毒活动）；2022 年 12 月起（趋势科技监测到滥用 Google PPC 竞价广告与新型 MSI/DLL 篡改加载器） · 主要波及北美、欧洲及全球企业与个人用户 · 微软与趋势科技报告均指出 IcedID 已由银行木马演变为“人手操作勒索软件（Human-operated ransomware）”与 Cobalt Strike 等后续载荷的核心初始接入入口（其中趋势科技实证记录了 15 个被劫持广告关键词的知名软件、银行及政府机构品牌）
* **涉事软件与样本**：
  * **恶意家族与检测名**：`IcedID`（银行木马 / 加载器）；趋势科技对 2022 年 12 月 PPC 广告变体的检测命名为 `TrojanSpy.Win64.ICEDID.SMYXCLGZ`。
  * **路径 A（官网表单路线）基础设施与载体**：合法企业网站联系表单、`sites.google.com/view/(?:id)?\d{9,}`（需登录 Google 账号后自动触发下载）、备选 `.top` 域名与 `googleusercontent` 页面；下载 `.zip` 内含高度混淆 `.js` 脚本，经 `WScript` 启动 `PowerShell` 下载 IcedID `.dat` 载荷及 Cobalt Strike 无阶段（stageless）DLL 信标；发件人化名均以 `"Mel"` 开头（如 `Melanie`、`Meleena`），伪造摄影/图库主题邮箱包括 `mphotographer550@yahoo.com`、`mephotographer890@hotmail.com`、`mgallery487@yahoo.com`、`mephoto224@hotmail.com`、`megallery736@aol.com`、`mshot373@yahoo.com`。
  * **路径 B（Google PPC 广告路线）仿冒品牌、TDS 与篡改 DLL**：
    * 被劫持关键词的 15 个品牌/应用：`Adobe`、`AnyDesk`、`Brave Browser`、`Chase Bank`、`Discord`、`Fortinet`、`GoTo`、`Libre Office`、`OBS Project`、`Ring`、`Sandboxie`、`Slack`、`Teamviewer`、`Thunderbird`、`US Internal Revenue Service (IRS)`。
    * 流量过滤基础设施：滥用合法的 `Keitaro` 流量分发系统（TDS）过滤安全研究员与沙箱流量。
    * 恶意安装包与篡改合法 DLL 载体：ZIP 压缩包内含 `MSI3480c3c1.msi`；被植入恶意 `"init"` 导出函数的著名开源/合法库包括 `tcl86.dll`（ActiveState TCL 组件）、`sqlite3.dll`（SQLite 数据库组件，第 270 号导出函数 `sqlite3_win32_write_debug` 被替换）、`ConEmuTh.x64.dll`（Far Manager 插件）及 `libcurl.dll`（CURL 库）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双渠道社工触达——官网表单法律恐吓或 Google 竞价广告置顶

* **行为序列与强迫交互**：
  1. **变体 A（2021 年 4 月，官网联系表单自动化投递）**：攻击者使用自动化工具绕过 CAPTCHA 防护，批量填写目标企业官网公开的“Contact Us”联系表单。表单提交后，由目标企业自身的官网邮件营销系统向内部法务、客服或行政收件箱发送格式完全合法的客户咨询模板邮件（主题常为 `'Contact Us'`、`'New Submission'`、`'Contact Form'`、`'Form submission'`），从而天然绕过反垃圾与发件人信誉过滤。攻击者填写以 `"Mel"` 开头的化名（`Melanie` / `Meleena`）与摄影主题格式邮箱（`名字片段 + 摄影词汇 + 3位数字`，如 `mphotographer550@yahoo.com`），在留言正文中声称收件方未经授权盗用其摄影作品或插画，威胁将提起法律诉讼，迫使收件人立即点击所附 `sites.google.com` 链接查看“侵权证据”。
  2. **变体 B（2022 年 12 月起，Google PPC 恶意广告劫持）**：攻击者在 Google Ads 购买高价值软件与机构关键词（覆盖 `AnyDesk`、`Slack`、`Adobe`、`Chase Bank`、`Fortinet`、`IRS` 等 15 类高频搜索词），使恶意赞助广告位居自然搜索结果上方或周边。当用户搜索诸如 `"AnyDesk"` 或 `"Slack"` 准备下载安装程序时，首条即误点攻击者购买的竞价广告。
* **真实诱骗原话 / 界面文案**：

> **【官网联系表单虚假版权侵权恐吓话术（微软安全团队披露实样原话）】**
> * `"Download it right now and check this out for yourself"`（直译：立即下载并亲自核查此事）
> * `"you could be sued"`（直译：你可能会遭到起诉）
> * `"it’s not legal"`（直译：这是违法的）
>
> **【原文转述话术】**
> * 变体 A 中，攻击者冒充摄影师、插画师或设计师，在企业网站联系表单留言中指控收件方未经许可使用了其图片或插画，声称将对其采取法律行动，并以高度紧迫的语气敦促点击 `sites.google.com` 链接核验所谓“被盗照片”。
> * 变体 B 中，被劫持 Google Ads 广告与克隆网站（如高仿 Slack、AnyDesk 下载页）完全复刻官方页面视觉与 `"Download"`（下载）按钮文案，诱导搜索下载软件的用户直接点击下载。

#### 阶段 2：依托 Google Sites 登录验证或 Keitaro TDS 过滤投放归档包

* **行为序列与强迫交互**：
  1. **变体 A（Google 账号登录门控与 `.top` 备用链）**：受害者点击邮件中的 `sites.google.com/view/...` 链接后，页面强制要求使用其 Google 凭据登录，以此身份验证层阻断自动化邮件沙箱与 URL 扫描器抓取载荷。登录完成后，页面自动下载一个恶意 `.zip` 文件。若主 `sites.google.com` 页面已被下线，则触发备用攻击链：先跳转至 `.top` 域名，再隐蔽访问 `googleusercontent` 页面触发恶意 `.zip` 下载。
  2. **变体 B（Keitaro TDS 环境筛查与高仿下载页）**：点击 Google 恶意广告的访客首先经过合法的 `Keitaro` 流量分发系统（TDS）筛查，剔除安全分析师与沙箱 IP/指纹；真实目标受害者随即被重定向至与官方外观高度一致的克隆官网（如伪造 Slack 或 AnyDesk 页面），点击 `"Download"` 按钮后下载内含恶意 Windows 安装包（`.msi`）的 `.zip` 压缩包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：WScript 混淆脚本或 MSI 定制动作配合“微创篡改 DLL”隐蔽执行

* **行为序列与强迫交互**：
  1. **变体 A（`WScript` → `PowerShell` → `rundll32.exe` 加载 `.dat`）**：用户解压下载的 `.zip` 并运行其中高度混淆的 `.js` 文件，系统调用 `WScript` 创建 Shell 对象拉起 `PowerShell`，进而下载 IcedID 主载荷（`.dat` 文件）、用于解密该 `.dat` 的 DLL 加载器以及无阶段 Cobalt Strike DLL 信标。随后通过 `rundll32.exe` 加载解密后的 `.dat` 文件进入执行阶段。
  2. **变体 B（`MsiExec.exe` 定制动作与高仿合法 DLL `"init"` 导出函数劫持）**：受害者从 `.zip` 中运行异常封装的 `.msi` 安装包（如 `MSI3480c3c1.msi`），触发四步进程代理链（MITRE T1218.007 / T1218.011 / T1027.009）：
     * `MsiExec.exe` 启动并派生首个 `rundll32.exe`；
     * `rundll32.exe` 通过 `zzzzInvokeManagedCustomActionOutOfProc` 执行定制动作 `"Z3z1Z"`；
     * 该定制动作再次派生第二个 `rundll32.exe`，直接调用篡改版加载器 DLL（如 `sqlite3.dll`、`tcl86.dll`、`libcurl.dll`、`ConEmuTh.x64.dll`）中位于最后一个导出序号的恶意 `"init"` 函数。
     * 为欺骗机器学习检测引擎与应用程序白名单系统，攻击者将合法 DLL 每个原有导出函数名的首字母替换为 `"h"`，仅把最后一个导出函数替换为恶意 `"init"`（例如将 `sqlite3.dll` 第 270 号导出函数 `sqlite3_win32_write_debug` 替换为 `init`），使文件 PE 结构在 PortEx Analyzer 可视化对比下几乎与官方正版 DLL 完全一致。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：主机侦察、浏览器凭据窃取与勒索软件前置驻留

* **行为序列与强迫交互**：
  1. **主机信息与安全软件侦察**：在变体 A 中，`rundll32.exe` 加载 IcedID `.dat` 后立即执行多条信息窃取与探测命令，覆盖主机环境发现、收集本地杀毒软件信息、获取 IP 与系统配置及域环境信息。
  2. **数据库凭据与银行信息外传**：IcedID 释放 `SQLite` 组件以读取并窃取浏览器本地数据库中保存的登录凭据，同时连接 C2 服务器下载模块，专职捕获与外传网银凭据等敏感数据，并通过创建计划任务实现持久化。
  3. **Cobalt Strike 部署与全网横向勒索**：IcedID 通过 C2 进一步拉取 Cobalt Strike 等远控植入物，使攻击者得以实施键盘交互式渗透（hands-on-keyboard attacks）、窃取更多高权限凭据、在企业内网横向移动，并最终投放人工操作勒索软件（human-operated ransomware）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **变体 B（2022 年 12 月 PPC 广告链）MSI 进程代理链与“微创篡改合法 DLL”对比特征（趋势科技实证）**：
  * **执行链**：`MsiExec.exe` → `rundll32.exe`（调用 `zzzzInvokeManagedCustomActionOutOfProc` 运行 `"Z3z1Z"`）→ `rundll32.exe`（以 `"init"` 导出函数加载 `MSI3480c3c1.msi` 释放的篡改 DLL）。
  * **篡改手法**：保留合法开源库完整 PE 结构与绝大部分代码段，将各原有导出函数名首字母统一改为 `"h"`，仅把末位序号导出函数（如 `sqlite3.dll` 序号 270 `sqlite3_win32_write_debug`）替换为恶意入口 `"init"`。
* **变体 A（2021 年 4 月官网表单链）微软 Microsoft 365 Defender 猎捕特征查询**：

```kql
EmailUrlInfo
| where Url matches regex @"\bsites\.google\.com\/view\/(?:id)?\d{9,}\b"
| join EmailEvents on NetworkMessageId
| where Subject has_any('Contact Us', 'New Submission', 'Contact Form', 'Form submission')
```

```kql
DeviceFileEvents
| where InitiatingProcessFileName in~("msedge.exe", "chrome.exe", "explorer.exe", "7zFM.exe", "firefox.exe", "browser_broker.exe")
| where FileOriginReferrerUrl has ".php" and FileOriginReferrerUrl has ".top" and FileOriginUrl has_any("googleusercontent", "google", "docs")
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Investigating a unique form of email delivery for IcedID malware - Microsoft](https://www.microsoft.com/en-us/security/blog/2021/04/09/investigating-a-unique-form-of-email-delivery-for-icedid-malware)
  * [IcedID Botnet Distributors Abuse Google PPC to Distribute Malware - Trend Micro](https://www.trendmicro.com/en/research/22/l/icedid-botnet-distributors-abuse-google-ppc-to-distribute-malware.html)
