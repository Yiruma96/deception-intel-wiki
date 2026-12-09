# [事件] 全屏伪造Windows安全更新蓝屏诱导Win+R执行隐写窃密器

* **攻击类型**：ClickFix 命令诱导（浏览器全屏伪造 Windows 更新 / 人机验证弹窗 + PNG 像素隐写多阶段内存加载窃密器）
* **活跃时间与地区**：2025 年 10 月初至 2025 年 11 月（Huntress 自 2025-10-01 起连续捕获集群告警，10-01 至 10-17 记录 5 份独立事件报告；11-13“Operation Endgame”行动关停 Rhadamanthys 基础设施后，截至 11-19 仍有集群 2 域名托管伪造更新页，但疑似停止下发最终载荷；Huntress 2025-11-24 与 Malwarebytes 2025-11 公开披露）· 全球 Windows 用户（含 Huntress 合作伙伴终端，Windows 更新诱饵源码含俄语注释；具体感染总量与涉案金额原文未披露）
* **涉事软件与样本**：
  * **伪装载体**：全屏高仿 Windows Update 蓝屏页（Windows Update Lure）、人机验证页（Human Verification / Robot Check Lure）
  * **恶意家族**：LummaC2（人机验证分支投递）、Rhadamanthys Stealer（伪造 Windows 更新分支投递）
  * **诱饵域名（Huntress IOC）**：`1e442295.consent-verify.pages[.]dev`、`5df43170.consent-verify.pages[.]dev`、`3b4ce6c9.consent-verify.pages[.]dev`、`6b04000.consent-verify.pages[.]dev`、`f6b04000.consent-verify.pages[.]dev`、`3e6eb645.consent-verify.pages[.]dev`、`d9e71335.consent-verify.pages[.]dev`（人机验证）；`xmcniiadpwqw[.]site`、`xcvcxoipoeww[.]site`（`192.124.176[.]103`）、`xoiiasdpsdoasdpojas[.]com`、`xpoalswwkjddsljsy[.]com`、`galaxyswapper[.]pro`（Windows 更新集群 1）；`cmevents[.]live`、`cmevents[.]pro`、`cosmicpharma-bd[.]com`、`groupewadesecurity[.]com`、`sportsstories[.]gr`、`virhtechgmbh[.]com`（Windows 更新集群 2）
  * **阶段载荷与 C2**：`81.90.29[.]64`（阶段 1 `hXXp://81.0x5a.29[.]64/ebc/rps.gz`）、`corezea[.]com`（阶段 2）、`141.98.80[.]175`（阶段 1 `hXXp://141.0x62.80[.]175/` 下 `tick.odd`、`gpsc.dat`、`ercx.dat`、`rtdx.dat`、`one.dat`、`very.dat`）、`securitysettings[.]live`、`94.74.164[.]136`（`hXXtp://94.74.164[.]136/fifx.odd`）；交互统计端点 `/r-pannel/stats.php`；LummaC2 C2：`hypudyk[.]shop`、`squatje[.]su/asdasd`、`bendavo[.]su/asdsa`、`conxmsw[.]su/vcsf`、`narroxp[.]su/rewd`、`squeaue[.]su/qwe`、`ozonelf[.]su/asd`、`exposqw[.]su/casc`、`vicareu[.]su/bcdf`
  * **端侧组件与运行特征**：`mshta.exe`、`powershell.exe`、`.NET` 反射加载程序集（内嵌 AES 加密清单资源 `cd8302542f494f4d8fbcb2d21425b316`）、Donut 打包 Shellcode、目标注入进程 `explorer.exe`（原文未以纯文本列出 SHA-256 哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导访问与全屏高仿系统界面欺骗

* **行为序列与强迫交互**：
  1. 受害者访问恶意站点或被篡改网站，触发两类 ClickFix 视觉诱饵之一：早期为 Cloudflare/人机验证风格页面，近期演进为全屏劫持的伪造 Windows Update 更新画面。
  2. 在 Windows 更新变体中，页面强制浏览器进入全屏模式，渲染逼真的蓝屏更新动画并刻意停滞于 95%，以系统安全更新尚未完成制造紧迫感。
* **真实诱骗原话 / 界面文案**：

> **【全屏伪造 Windows 更新蓝屏界面文案】**
> * `"Working on updates. Please do not turn off your computer. Part 3 of 3: Check security 95% complete"`（正在进行更新。请勿关闭您的计算机。第 3 部分（共 3 部分）：安全检查已完成 95%。）
> * `"Attention! To complete the update, install the critical Security Update"`（注意！为完成更新，请安装关键安全更新。）
>
> **【原文转述话术】**
> * 人机验证变体以“Human Verification / Robot Check（人机验证）”界面提示访客依序完成手动操作以通过验证。

#### 阶段 2：剪贴板静默写入与按键引导交互

* **行为序列与强迫交互**：
  1. 在人机验证页，网页脚本将加密存放的二阶段 JavaScript 动态解密后通过内存 `Blob URL` 注入并立即销毁临时地址，调用剪贴板写入接口静默写入待执行指令。
  2. 在 Windows 更新页，未混淆脚本直接将 `mshta` 命令写入系统剪贴板，并通过 `sendStat()` 向 `/r-pannel/stats.php` 发送 `POST` 请求上报交互状态。
  3. 界面展示分步键盘操作指令，诱导用户按下 `Win+R` 打开运行框、`Ctrl+V` 粘贴并按回车确认。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 页面明确指引用户依次按下 `Win+R` 调出 Windows 运行框、按 `Ctrl+V` 粘贴剪贴板中的命令并点击确认或按 `Enter` 执行。

#### 阶段 3：用户自触发 `mshta` 与无文件内存加载

* **行为序列与强迫交互**：
  1. 受害者按下快捷键并确认后，`explorer.exe` 拉起 `mshta.exe` 请求第二八位十六进制编码的 IP 地址（如 `81.0x5a.29[.]64` 或 `141.0x62.80[.]175`）及高频轮换路径上的 JScript 载荷。
  2. JScript 在内存中启动经大量垃圾代码混淆的 PowerShell 脚本，进而通过 XOR 解密并反射加载第三阶段 `.NET` 程序集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：PNG 像素隐写提取、进程注入与凭据窃密

* **行为序列与强迫交互**：
  1. 第三阶段 `.NET` 加载器解密内嵌 AES 加密清单资源（如 `cd8302542f494f4d8fbcb2d21425b316`），在内存中还原出视觉上完全正常的 PNG 图像文件。
  2. 定制隐写模块按行步长读取 PNG 像素数据，从红色（R）色彩通道提取并逐字节还原经 Donut 打包的 Shellcode。
  3. 载荷动态编译并反射调用第四阶段 C# 注入模块，将 Shellcode 注入 `explorer.exe` 内存中执行，释放 LummaC2 或 Rhadamanthys 窃密器窃取敏感信息并回传 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **动态解密与内存脚本注入**：人机验证站点将二阶段代码加密存于 `ENC` 变量，通过十六进制密钥转换、Base64 解码与滚动 XOR 解密后封装为 `Blob` 对象并经 `URL.createObjectURL` 注入 `<script>` 标签，加载完成随即调用 `URL.revokeObjectURL` 清除溯源地址；Windows 更新诱饵源码未混淆并含俄语注释。
* **网络指标变形与多层垃圾混淆**：第一阶段 `mshta` 命令将目的 IPv4 地址第二八位固定转为十六进制表示（如 `0x5a`、`0x62`）并频繁更换 URI 路径以规避静态拦截；第二阶段 PowerShell 填充冗余垃圾指令，掩盖核心 XOR 解密与 `.NET` 反射加载流程。
* **万级空跳板与像素通道隐写架构**：第三阶段 `.NET` 程序集主入口串行调用 10,000 个空函数构建控制流跳板，配合超长随机符号名及配置字段 AES/Base64 双重加密（披露样本 AES Key `909cdc682e43492e`、IV `01fe83e20bbe47f2`）对抗逆向分析；核心 Shellcode 经 `System.Drawing.Bitmap` 与 `LockBits()` 在 `BGRA` 红色通道中提取并解码，最终由即时编译的内存注入器劫持 `explorer.exe`。
* **端侧防御聚焦**：此类攻击完全依赖用户手动操作系统运行对话框，通过策略禁用 Windows 运行框并审计终端进程链中 `explorer.exe` 异常拉起 `mshta.exe` 或 `powershell.exe` 的行为可有效阻断执行链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix Gets Creative: Malware Buried in Images - Huntress](https://www.huntress.com/blog/clickfix-malware-buried-in-images)
  * [New ClickFix wave infects users with hidden malware in images and fake Windows updates - Malwarebytes](https://www.malwarebytes.com/blog/news/2025/11/new-clickfix-wave-infects-users-with-hidden-malware-in-images-and-fake-windows-updates)
