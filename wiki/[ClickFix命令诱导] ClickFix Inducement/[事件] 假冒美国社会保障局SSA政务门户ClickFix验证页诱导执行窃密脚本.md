# [事件] 假冒美国社会保障局SSA政务门户ClickFix验证页诱导执行窃密脚本

* **攻击类型**：ClickFix 命令诱导 · 政务门户/人机验证仿冒（假冒 CAPTCHA / Cloudflare Turnstile / Word 错误 / 社交平台验证）诱导终端粘贴执行命令
* **活跃时间与地区**：2024 年 3 月 – 2025 年 8 月（主案美国 SSA 仿冒活动观测于 2025 年 6 月 2 日）；波及北美（美国、加拿大）、欧洲（葡萄牙、德国、瑞士、卢森堡、法国、匈牙利）及墨西哥等全球多国政府、金融、交通、教育与企业用户；每日针对全球数千台企业及个人终端，2025 年初在已部署 EDR 的环境中仍每月影响数千台设备；关联分支规模包括 Storm-1607 投放数万封钓鱼邮件、Storm-0426 投放数千封邮件、盗版影视恶意广告单日引流数万至数十万独立访客，以及地下黑产 ClickFix 构建器（月租 200–1,500 美元或单买 200–500 美元）
* **涉事软件与样本**：仿冒美国社会保障局（SSA）、葡萄牙税务机关、Microsoft Word、Cloudflare Turnstile、Google reCAPTCHA、Google Meet、Discord 及美国运营商 Spectrum；投递工具及载荷包括 ScreenConnect（`ClientSetup.exe`）、Lampion、DarkGate、MintsLoader、Lumma Stealer、Latrodectus、OBSCURE#BAT（r77 Rootkit）、AsyncRAT、Xworm、NetSupport、SectopRAT 与 Atomic macOS Stealer（AMOS，含 Poseidon/Odyssey 变体）；钓鱼与 C2 域名/URL 包括 `access-ssa-gov[.]es`、`access-ssa-gov[.]es/ClientSetup.exe`、`mein-lonos-cloude[.]de`、`derko-meru[.]online`、`tesra[.]shop`、`cqsf[.]live`、`binancepizza[.]info`、`panel-spectrum[.]net`、`applemacios[.]com/vv/install.sh`、`applemacios[.]com/vv/update`、`hxxps[:]//applemacios[.]com/getrur/update`、`guildmerger[.]co/verify/eminem`、`files.catbox[.]moe/snenal.bat`；关联 C2 IP 包括 `185.234.72[.]186`、`45.94.31[.]176`、`3.138.123[.]13`、`16.171.23[.]221`、`3.23.103[.]13`、`83.242.96[.]159`、`5.8.9[.]77`；披露样本 SHA-256 哈希包括 `061d378ffed42913d537da177de5321c67178e27e26fca9337e472384d2798c8`、`592ef7705b9b91e37653f9d376b5492b08b2e033888ed54a0fd08ab043114718`、`8fb329ae6b590c545c242f0bef98191965f7afed42352a0c84ca3ccc63f68629`、`d9ffe7d433d715a2bf9a31168656e965b893535ab2e2d9cab81d99f0ce0d10c9`、`f77c924244765351609777434e0e51603e7b84c5a13eef7d5ec730823fc5ebab`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **主案（2025 年 6 月假冒美国 SSA 政务门户战役）**：攻击者利用被攻陷的合法巴西域名对外批量投递钓鱼邮件，谎称收件人的社会保障对账单存在异常，邮件页脚刻意嵌入 SSA 官方社交媒体真实链接以绕过垃圾邮件过滤并降低戒心。
  2. 邮件内的行动号召按钮标注为“下载对账单”，其超链接并未直指钓鱼站，而是经过 Google Ads URL 重定向中转，既规避邮件安全网关静态扫描，也使常规“悬停链接查验域名”的防御手段失效。
  3. **同类 ClickFix 引流变体（2024–2025 年）**：
     - **Storm-1607（2024 年 5 月）**：向美加机构发送数万封发票/付款主题邮件，附带 `reports_528647.html` 等本地 HTML 诱饵；
     - **Storm-0426（2025 年 3 月）**：向德国用户发送数千封仿冒主机托管商账单的邮件，通过 Prometheus 流量分发系统（TDS）跳转至 `mein-lonos-cloude[.]de`；
     - **Lampion 银行木马战役（2025 年 5–6 月）**：邮件附带含 HTML 的 ZIP 压缩包，打开后跳转至假冒葡萄牙税务机关门户；
     - **恶意广告与路过式挂马（2025 年 3–5 月）**：用户在免费/盗版影视站点击播放按钮被重定向至 `tesra[.]shop`（单日达数万至数十万访客），或访问被入侵 WordPress 站点时原页面闪现后被 Storm-0249 替换为假 Cloudflare Turnstile 页面（`cqsf[.]live`）。
* **真实诱骗原话 / 界面文案**：

> **【假冒 SSA 钓鱼邮件按钮文案】**
> * `"Download Statement"`（下载对账单）
>
> **【原文转述话术】**
> * 邮件声称收件人的社会保障对账单（social security statement）存在问题，催促其立即点击下载核对。

#### 阶段 2：诱导进入与人机验证欺骗

* **行为序列与强迫交互**：
  1. 受害者点击主案邮件按钮后被跳转至托管在西班牙顶级域名的假冒 SSA 门户（`access-ssa-gov[.]es`），页面以真实 SSA 官网的模糊背景图作为衬底以制造熟悉感与权威感。
  2. 页面随即弹出伪造的 CAPTCHA 人机验证窗口，引导用户完成“人类身份核验”方可继续访问对账单。
  3. 在同类验证页模板中（如 `binancepizza[.]info` 仿冒 Cloudflare Turnstile、`guildmerger[.]co/verify/eminem` 仿冒 Discord 频道加入验证、以及 2025 年 5 月底仿冒美国运营商 Spectrum 的 `panel-spectrum[.]net`），页面在用户点击“验证”或“备用验证”按钮时，后台静默通过浏览器剪贴板接口写入混淆后的系统命令，而前端动画（如 `runVerification()` 加载旋转框）掩盖了这一操作。
* **真实诱骗原话 / 界面文案**：

> **【假冒人机验证 / 故障修复交互界面文案】**
> * `"Verify you are human"`（验证您是人类）
> * `"Alternate verification"`（备用验证）
> * `"How to fix"`（如何修复）
> * `"Aw, Snap!"`（网页崩溃提示：哦，崩溃了！）
> * `"Click the Alternate verification button and follow the instructions to complete human verification."`（点击备用验证按钮并按指引完成人机验证。）

#### 阶段 3：端内强迫交互与运行框粘贴执行

* **行为序列与强迫交互**：
  1. 诱骗界面向受害者展示分步操作指引，诱导其按下 `Win + R` 打开 Windows“运行”对话框（或打开 Windows Terminal / PowerShell，或针对 macOS 引导至系统终端），随后粘贴剪贴板内容并按回车执行。
  2. 为规避 Windows Terminal 粘贴多行命令时弹出的安全警告，早期直接诱导打开终端的手法演变为统一诱导使用不提示多行警告的 `Win + R` 运行框；同时，攻击者在命令尾部追加看似良性的人机校验码或安全标识注释，利用运行框较窄的可见宽度隐藏前方真正的载荷拉取指令。
  3. 在 Spectrum 仿冒战役中，即便受害者使用 macOS 设备，网页前端仍展示 Windows 操作指引，但后台会根据设备类型向剪贴板写入适配 macOS Bash 的窃密命令。
* **真实诱骗原话 / 界面文案**：

> **【剪贴板命令尾部伪装校验标识与良性文本】**
> * `"✅ \"I am not a robot – reCAPTCHA Verification ID: XXXX\""`（✅ “我不是机器人 – reCAPTCHA 验证 ID：XXXX”）
> * `"# I am not a robot: CAPTCHA Verification UID: XXXX"`（# 我不是机器人：CAPTCHA 验证 UID：XXXX）
> * `"# \"Human, not a robot: CAPTCHA: Verification ID: XXXX\""`（# “人类，非机器人：CAPTCHA：验证 ID：XXXX”）
> * `"✔️ \"Cloud identificator:XXXX\""`（✔️ “云端标识符：XXXX”）
> * `"Microsoft Defender Services Secure Access"`（Microsoft Defender 服务安全访问）
> * `"System Password:"`（系统密码：——macOS 变体在终端循环弹出的系统密码索要提示）

#### 阶段 4：窃密、远控植入与持久化收割

* **行为序列与强迫交互**：
  1. **SSA 主案（ScreenConnect 远控植入）**：用户执行 PowerShell 指令后，主机从 `access-ssa-gov[.]es/ClientSetup.exe` 下载并运行被滥用的合法远程管理软件 ScreenConnect，使攻击者获得受害终端完整远程控制权限，进而窃取数据、部署后续恶意软件或实施监控。
  2. **Lampion 多阶段感染链**：PowerShell 下载第一阶段混淆 `.vbs` 并写入 `%TEMP%` 目录，创建隐藏计划任务调度第二阶段 `.vbs` 执行，随后从 `16.171.23[.]221` 拉取更大体积的第三阶段 `.vbs` 实施主机侦察、防病毒与沙箱检测及 C2 回传（`3.23.103[.]13` 等），并在 Windows 启动文件夹写入以主机名命名的 `.cmd` 脚本同时触发系统重启，重启后借助 `rundll32.exe` 加载大型 DLL（观察到的样本中最终下载指令被注释停用）。
  3. **macOS AMOS 窃密链**：脚本读取当前用户名并利用 `dscl . -authonly` 循环校验直至受害者输入正确系统密码、将其存至 `/tmp/.pass`，随后从 `applemacios[.]com` 下载载荷并借助窃取的密码执行特权去隔离属性操作与赋权启动，部署 AMOS 窃密木马收割浏览器 Cookie、保存密码及加密货币钱包凭据。
  4. **其他分支收割**：DarkGate、Lumma Stealer、Latrodectus、MintsLoader 及 r77 Rootkit 等通过无文件内存注入（借助 `msbuild.exe`、`regasm.exe`、`powershell.exe` 等系统组件）实现键盘记录、凭据窃取、挖矿及隐蔽持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **前端剪贴板劫持触发机制**：报告对比了两类典型实现——其一（如 `binancepizza[.]info`）借助 Font Awesome 样式伪造 Cloudflare Turnstile 外观，在隐藏内联框架 `field.html` 中通过 `contentEl` 监听勾选并触发 `runVerification()` 动画，随后向父窗口发送 `postMessage("trigger")`，由父页面监听后调用现代剪贴板接口 `navigator.clipboard.writeText(codeToCopy)` 写入恶意指令；其二（如伪造 Discord 的 `guildmerger[.]co/verify/eminem`）直接在主窗口通过 `verifyBtn` 的 `addEventListener` 调用 `navigator.clipboard.writeText(command)` 完成一键写入，部分老旧模板仍使用已废弃的 `document.execCommand()`。
* **多态混淆与伪装对抗**：命令行广泛采用嵌套 `cmd.exe`/`powershell.exe` 堆叠、`^` 符号插入转义、字符串拼接拆分（`&` 分隔符与 `$1` 字符索引拼接）、Base64 编码及良性标识注释尾部填充；恶意 HTA 脚本常被重命名为 `.mp3`、`.mp4`、`.ogg`、`.png` 等媒体扩展名或采用双扩展名（如 `file.hta.mp4`）绕过文件类型审查；短链与商业化 ClickFix 构建器（集成了 Anti-VM、UAC 绕过、延时执行及多语言模板）显著降低了攻击门槛。
* **检测与防御要点**：由于指令由用户在 `explorer.exe` 拉起的运行框中手动触发，Windows `RunMRU` 注册表轨迹与脚本块日志（AMSI / PowerShell 监控）成为识别异常系统组件调用（如 `powershell`、`mshta`、`rundll32`、`curl`）与网络出站阻断的关键观测面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Think before you Click(Fix): Analyzing the ClickFix social engineering technique - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique)
