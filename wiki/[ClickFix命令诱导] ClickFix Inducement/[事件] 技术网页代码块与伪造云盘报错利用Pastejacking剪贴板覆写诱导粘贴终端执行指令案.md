# [事件] 技术网页代码块与伪造云盘报错利用Pastejacking剪贴板覆写诱导粘贴终端执行指令案

* **攻击类型**：ClickFix 命令诱导 · Pastejacking（剪贴板覆写劫持）——利用技术网页代码块复制事件或伪造 OneDrive/Word 连接报错界面将隐藏恶意命令及换行符写入剪贴板，诱导粘贴终端直接触发执行
* **活跃时间与地区**：2024 年 5 月 – 6 月（重点披露波次为 2024 年 5 月 2 日、5 月 8 日、5 月 17 日与 5 月 27–28 日，SecurityWeek 同期解析早期 Dylan Ayrey 技术原型）；波及全球多行业用户，5 月 27–28 日主波次重点针对西欧（法国、德国、西班牙）与北美（美国、加拿大），其中 75% 投向 B2B 企业目标、25% 投向 B2C 个人用户；定量发送规模：5 月 27–28 日通过 17 个攻击者控制域名发送 **105,640 封**钓鱼邮件，5 月 17 日通过 11 个域名发送约 **43,600 封**，5 月 8 日发送约 **57,500 封**（PDF 诱导假 Java 安装包），5 月 2 日发送约 **43,600 封**
* **涉事软件与样本**：仿冒 **Microsoft OneDrive**（假冒加载 `"Reports.pdf"`）、**Microsoft Office Word** 及 **Java 安装程序**；恶意家族 **DarkGate**（借助 `AutoIt3.exe` 与 `script.a3x` 执行）；钓鱼附件与本地落地文件名包括 `clarify_27-May_{6位随机数字}.html`、`Scanned_05_28-2024__{6位随机数字}.html`、`c:\downloads\pl.zip`、`c:\users\public\Dp.hta`；5 月 27–28 日发信域名（17 个）包括 `megabrightsigns[.]com`、`languangjob[.]com`、`top10nursingschools[.]com`、`rumsfeldfinance[.]com`、`quantummerchandise[.]com`、`sonicwarrior[.]org`、`scsho[.]com`、`euthanizerent[.]com`、`xpacgdh[.]com`、`welcomenymegoo[.]com`、`shawlasereye[.]com`、`bloggersua[.]com`、`ruthlesslyfests[.]com`、`shirleymallin[.]com`、`nightstarmusic[.]com`、`rumsfeldsecurity[.]com`；5 月 17 日发信域名（11 个）包括 `ethspark[.]com`、`exportersnet[.]com`、`languangjob[.]com`、`yerembe[.]com`、`eiqtechnology[.]com`、`wthome[.]cn`、`gwempresarial[.]com`、`udportuariosdisarp[.]com`、`automobile-locksmith[.]com`、`shanteauconsulting[.]com`；恶意载荷与 C2 URL 包括 `hxxps://kostumn1.ilabserver.com/1.zip`、`hxxps://jenniferwelsh.com/header.png`、`hxxps://mylittlecabbage.net/qhsddxna`、`hxxp://mylittlecabbage.net/xcdttafq`、`hxxps://linktoxic34.com/wp-content/themes/twentytwentytwo/dark.hta`、`hxxps://dogmupdate.com/rdyjyany`、`hxxps://adztrk.com/ouh5d`；样本 SHA-256 哈希包括 `5316fc2cb4c54ba46a42e77e9ee387d158f0f3dc7456a0c549f9718b081c6c26`（`1.zip`）、`237d1bca6e056df5bb16a1216a434634109478f882d3b1d58344c801d184f95d`（`AutoIt3.exe`）、`493fb733897f4c3d7adf01d663e711e2e47240bfdf5b99abd230aa809f43a8cf`（`script.a3x`）、`6799222df869a6440bc3372604c36f25efc784292d74901fb2b62695f00acd67`（`header.png`）、`4b61c21167fbe9a6573fdb6e68889fd4db180e7a8d41b9ee049ca6d54341c8f9`（`qhsddxna`）、`9a8b0ebe7b18da6e638fdc9f7e1353c56a561419b12932aff6b0a42a7fe6ac12`（`xcdttafq`）、`0116d3f7e5ecafaf572141a6eaf3bffa80ff04519872be77f07f4b284272db5d`（`script.a3x`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼投递与技术网页复制诱饵接触

* **行为序列与强迫交互**：
  1. **DarkGate 钓鱼波次（2024 年 5 月）**：攻击者使用 `accounting`、`bill`、`fastsupport`、`lexisnexis`、`noreply` 等前缀与批量注册/控制域名，向企业与个人邮箱投递以“未付账单（unpaid bill）”或“急需审阅完成文档”为主题的紧迫性钓鱼邮件，附件夹带 HTML 文件（`clarify_27-May_{6位数字}.html` 或 `Scanned_05_28-2024__{6位数字}.html`）。
  2. **技术网页代码块原型（SecurityWeek 披露机制）**：在技术社区或博客场景中，攻击者构造看似无害的排障/示例命令行代码块，利用开发者日常从网页复制指令至终端的习惯设下陷阱；只要受害者使用键盘快捷键复制页面任意片段，JavaScript 事件监听器即可触发剪贴板覆写。
* **真实诱骗原话 / 界面文案**：

> **【技术网页代码块原型视觉文本】**
> * `"echo “not evil”"`（打印“非恶意”——用户以为自己正在复制的良性示例命令）
>
> **【原文转述话术】**
> * 5 月 27–28 日钓鱼邮件以未付账单或紧急文件核验为由，制造紧迫感与权威感，催促收件人立即打开附带的 HTML 文档。

#### 阶段 2：伪造 OneDrive / Word 报错弹窗与权威文档背书

* **行为序列与强迫交互**：
  1. 受害者双击打开 HTML 附件后，页面渲染出一个仿冒 **Microsoft OneDrive** 文件夹界面并显示旋转加载圈，伪装正在打开名为 `"Reports.pdf"` 的文档（5 月 2 日与 5 月 17 日波次则伪装为 Microsoft Office Word 文档异常）。
  2. 加载动画持续约 2 秒后自动隐藏，界面随即弹出“连接错误”警告框，声称文档因网络/DNS 缓存问题无法打开，需要手动刷新本地 DNS 缓存方能修复。
  3. 页面全局事件监听器在用户点击错误框以外的任意区域时触发浏览器弹窗告警；同时弹窗内提供 `"Details"`（详情）按钮，真实跳转至微软官方 DNS 排障文档网页，以此建立高度可信度并打消用户疑虑。
* **真实诱骗原话 / 界面文案**：

> **【假冒 OneDrive 云盘报错界面与交互按钮文案】**
> * `"Failed to connect to the “OneDrive” cloud service."`（未能连接到“OneDrive”云服务。）
> * `"Details"`（详情——点击后跳转微软官方 DNS 排障文档的真实链接按钮）
> * `"How to fix"`（如何修复——触发剪贴板劫持的核心诱骗按钮）

#### 阶段 3：Pastejacking 剪贴板覆写与终端粘贴强迫交互

* **行为序列与强迫交互**：
  1. 当受害者在伪造报错框中点击 `"How to fix"` 按钮时，界面弹出分步修复指引，诱导其打开 Windows 终端或 PowerShell 控制台并将剪贴板内容粘贴执行。
  2. 后台 JavaScript 函数 `JJ` 同步激活：先用 `atob` 解码预先隐藏在网页 `<title>` 标签内的恶意文本，再调用浏览器剪贴板接口 `execCommand("copy")` 覆写系统剪贴板（Pastejacking）。
  3. **Pastejacking 换行免回车触发机制**：如安全研究员 Dylan Ayrey 演示的 PoC 所示，攻击者在被写入剪贴板的恶意指令后方或中间夹带换行符 `\n`（如将 `"echo “not evil”"` 替换为 `"echo “evil”\n"`，甚至叠加清屏命令、回显伪装命令或针对 Vim 的十六进制控制字符），使命令在粘贴进传统终端的瞬间无需用户按下回车键即刻自动执行；终端如 iTerm 或 Cmder 会针对含换行符的粘贴内容弹出警告，而 Apple Safari 则不支持此类脚本剪贴板劫持。
* **真实诱骗原话 / 界面文案**：

> **【Pastejacking 剪贴板暗中覆写原型载荷】**
> * `"echo “evil”\n"`（打印“恶意”并附带自动换行符——后台写入剪贴板以替代用户所选文本的原型指令）
>
> **【原文转述话术】**
> * 点击 `"How to fix"` 后弹出的指引界面提示受害者打开 Windows 终端或 PowerShell 控制台并粘贴剪贴板中的“修复命令”。

#### 阶段 4：假装修复成功、静默拉取与 DarkGate 植入收割

* **行为序列与强迫交互**：
  1. **5 月 27–28 日主线载荷执行**：用户粘贴并运行命令后，脚本首先执行良性命令 `ipconfig /flushdns` 清空本地 DNS 缓存，使受害者误以为“DNS 故障确实正在修复”；随即调用 PowerShell `iex` 解码执行一段 Base64 载荷，并调用 `Set-Clipboard -Value " "` 将剪贴板覆写为四个空格以销毁取证痕迹。
  2. 解码后的脚本向 `c:\downloads` 目录下载 `hxxps://kostumn1.ilabserver.com/1.zip`，解压出合法的 GUI 自动化解释器 `AutoIt3.exe` 与编译恶意脚本 `script.a3x`，删除 ZIP 原包后启动 `AutoIt3.exe` 运行 `script.a3x`，完成 **DarkGate** 远控与窃密木马部署。
  3. 为进一步稳住受害者，恶意脚本最后通过 `System.Windows.Forms.MessageBox` 弹出伪造的系统提示框，告知“操作已成功完成，请刷新页面”。
  4. **5 月 17 日变体链**：剪贴板命令借助最小化 PowerShell 从伪装图片地址 `hxxps://jenniferwelsh.com/header.png` 下载并保存为 `c:\users\public\Dp.hta`，清理剪贴板后执行该轻度混淆 HTA；HTA 继续从 `hxxps://mylittlecabbage.net/qhsddxna` 拉取二阶段 PowerShell 并下载包含 `AutoIt3.exe` 与 `script.a3x` 的压缩包（脚本内含翻译为“正在打开计算器”的西班牙语特征串）。
* **真实诱骗原话 / 界面文案**：

> **【载荷执行完毕后弹出的伪造系统成功提示框】**
> * `"The operation completed successfully, please reload the page"`（操作已成功完成，请重新加载页面）

---

### 真实样本静态逆向与代码对抗特征

* **网页侧隐藏载荷与剪贴板覆写**：5 月 27–28 日 HTML 附件将 Base64 编码命令藏匿于网页 `<title>` 元素中，待用户点击 `"How to fix"` 后由 `JJ` 函数调用 `atob()` 解码并借助已废弃但兼容性极广的 `execCommand("copy")` 写入剪贴板；配合前端先执行 `ipconfig /flushdns` 与末尾清理剪贴板（写入空格），显著降低用户察觉异常的概率。
* **多阶段无害外衣与扩展名伪装**：攻击基础设施将恶意 HTA 载荷伪装为图片文件（`header.png`）托管，通过命令行重命名为 `.hta` 落地执行，并利用合法的 `AutoIt3.exe` 引擎加载二进制编译脚本 `script.a3x` 逃避传统 PE 可执行文件查杀。
* **防御与检测锚点**：Pastejacking 的关键风险在于页面可见文本/用户预期操作与实际进入剪贴板缓冲区的内容存在实质性背离，且终端粘贴包含多行换行符或远程拉取指令时存在自动触发执行风险；终端安全检测应重点核查剪贴板写入源、异常换行控制符以及由浏览器交互紧接着触发的 `powershell` / `mshta` / `AutoIt3.exe` 进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Darkgate Pastejacking – Analysis and Breakdown of the Attack Chain - Hornetsecurity](https://www.hornetsecurity.com/en/blog/darkgate-pastejacking-analysis)
  * [Pastejacking Attack Allows Hackers to Execute Malicious Code - SecurityWeek](https://www.securityweek.com/pastejacking-attack-allows-hackers-execute-malicious-code)
