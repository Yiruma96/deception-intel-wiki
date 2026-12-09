# [事件] 假Cloudflare Turnstile人机验证倒计时弹窗诱按Win+R粘贴执行StealC

* **攻击类型**：ClickFix 命令诱导（假 Cloudflare / Google 人机校验弹窗、TDS 流量分发与多阶段无文件加载）
* **活跃时间与地区**：2025 年底至 2026-07（Malwarebytes 披露与更新，关联 2026-09-06 本地实样捕获）· 全球跨平台（覆盖 Windows、macOS、Linux 与 Android；本地实样内置英语与俄语双语自适应字典）· 关联超 `20` 个 `SyncTDS` 面板域名与 `TrafficTDS` 多端分发套件，`ResiLoader` 驱动层模块具备终止超 `140` 个 AV/EDR 进程的能力
* **涉事软件与样本**：
  * **伪装载体与框架**：仿冒 `Cloudflare` 人机验证页（含 `.pages.dev` 子域及过期回购域）、仿冒 `Google reCAPTCHA` / 异常登录 / `Google Meet` 音频修复页、假造 `"My QR Generator"` 服务页；内置工具链包含 `IClickFix`、`CustomCaptcha`、`SECURITY GATEWAY`、`SyncTDS`、`TrafficTDS` 与本地实样 `ClickFix-Cloudflare`（`index.html`，借 `www[.]google[.]com/s2/favicons` 与 `site` 参数动态仿冒域名）
  * **投递恶意家族**：`StealC`（经木马化 `Franz` 应用与 `.NET NativeAOT` 加载器 `ResiLoader` / BYOD 驱动 `pcdhost.sys` 投放）、`HijackLoader`、`Remus`、`Amatera Stealer`、`CastleLoader`、`NetSupport RAT`、`Rust Stealer` 及 `Deno Loader` + PowerShell 窃密器
  * **典型域名、R2 桶、IP 与 C2（已去活）**：
    * 诱导域与 TDS：`dasdasdikasjdas[.]click`（`151[.]240[.]151[.]126`）、`maskingofking[.]xyz`（`193[.]111[.]117[.]6`）、`onegeekworld[.]com`、`thefirmos[.]com`、`antibotv3[.]com`、`centralwildcats[.]com`、`p-floribunds.pages[.]dev`、`pg-altirade2.pages[.]dev`、`generator-qrcode[.]online`、`regdev-google[.]com`、`dropboxi[.]com`、`unitedstateverif[.]com`、`bigflaredefence[.]com`
    * Cloudflare R2 载荷桶（托管 `libEGL.zip`、`Safe-1.zip`、`arworks.zip`、`water-night.zip`、`traffic1.msi` 等）：`pub-7080e0c20a0e47ca95a476869c532367.r2[.]dev`、`pub-4ed7b8ecee744dea930d74ba4ac74285.r2[.]dev`、`pub-620528e2dc874e16937673265aa23d39.r2[.]dev`、`pub-9682d5896df841679c5a17eb41273f89.r2[.]dev`、`pub-18d99d0d18b94e85824c1cc4d5b5c637.r2[.]dev`、`pub-0170eabb9df346bd822f863b7c3946e3.r2[.]dev`
    * C2 与关联 IP（`Dedik Services Limited` 等）：`completstep[.]com`（木马化 `Franz` C2）、`146[.]19[.]248[.]120`（`StealC` C2）、`popularcard[.]shop`（`Rust Stealer` C2）、`xzz[.]proxygrid[.]cc`（`Amatera` C2）、`eventlogerps1[.]ink` / `be231ro963[.]com`（`Deno Loader`）、`85[.]239[.]149[.]16`、`93[.]152[.]224[.]29`；本地实样外联域 `installjournaltrace[.]nocheat[.]sbs`
  * **样本哈希（MD5 / SHA-256）**：
    * Malwarebytes 披露 MD5：`ResiLoader` DLL `72907d0ca3258365838626f6a8d993a6`、`StealC` `0234E3188F2883A438B3F2BEAB7A78B2`、`Remus` `6a9ac6b3fff7b695dbd4df6ff7f6c516`、`Amatera Stealer` `206ce339febca0c3bcc850f42595fc63`、`NetSupport RAT` `eee416efcb1e33f220cdb4b05496a07a`、`Rust Stealer` `b8d53740024d126cb55f83854335a4ab`
    * 本地实样 `ClickFix-Cloudflare` SHA-256：`2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c`（本地归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-Cloudflare_2425a3adb4c1_2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-Cloudflare_2425a3adb4c10c34.html`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借 TDS 流量池、过期域名与多元假服务页引流至假验证入口

* **行为序列与强迫交互**：
  1. 攻击者通过受损网站、重购过期域名（附带 `zoneid`、`clickid`、`country`、`device` 等广告联盟跳转参数）、Cloudflare `.pages.dev` 静态托管及自建假服务（如模糊二维码生成站 `"My QR Generator"`），经 `SyncTDS` 与 `TrafficTDS` 按访客操作系统（Windows/macOS/Linux/Android）智能分流。
  2. 桌面端访客落地高仿 `Cloudflare`、Google `reCAPTCHA`、Google 异常登录或 `Google Meet` 音频故障页（Android 访客则在 `TrafficTDS` `"APK manager"` 下被导向 `"Update Required"` 假更新页）；本地实样 `2425a3ad` 还会按浏览器语言自动切换英/俄双语，并借 `site` 参数与 Google Favicon 接口实时盗用目标网站图标。
* **真实诱骗原话 / 界面文案**：

> **【Malwarebytes 披露各诱饵模板核心提示文案】**
> * `"Manual Verification Required"` / `"Verify you're human"` / `"Verify you are human"`（英语：“需要手动验证” / “验证您是人类”）
> * `"New sign-in with trusted token"`（英语：仿冒 Google 未授权登录诱饵，诱导复制命令将设备设为受信任主设备）
> * `"fix audio driver"` / `"My QR Generator"` / `"Update Required"`（英语：假 Google Meet 音频故障修复 / 假二维码生成器 / Android 假更新拦截）
>
> **【本地实样双语 Cloudflare 安全检测界面文案（2425a3ad）】**
> * `"Checking if you are human. This may take a few seconds."` / `"Проверяем, что вы человек. Это может занять несколько секунд."`（英语/俄语：“正在检查您是否为人类，这可能需要几秒钟。”）
> * `"needs to review the security of your connection before proceeding."` / `"должен проверить безопасность вашего соединения перед продолжением."`（英语/俄语：“需要在继续之前检查您的连接安全性。”）

#### 阶段 2：点击复选框或受控闸门触发剪贴板隐藏注入

* **行为序列与强迫交互**：
  1. 访客点击 `"I'm not a robot"` 复选框时，页面分别经 `CustomCaptcha` 类的 `startVerification()`、`SECURITY GATEWAY` 模块或离屏只读文本框（本地实样 `2425a3ad` 同时挂载全局 `copy` 事件拦截以防剪贴板内容被意外覆盖），将指向公网 IP 或荷载域的远程拉取执行命令静默写入系统剪贴板。
  2. 部分 Google 登录主题套件还内置 `"approval gate"` 人工审批开关，由攻击者后台实时挑选向受害者下发的指令；并支持调用 `/api/driver-clipboard.php` 按终端类型分别下发 `Windows` 或 `macOS` 命令模板。
* **真实诱骗原话 / 界面文案**：

> **【本地实样人机验证复选框文案（2425a3ad）】**
> * `"Verify you are human by completing the action below."` / `"Подтвердите, что вы человек, выполнив действие ниже."`（英语/俄语：“完成下方操作以验证您是人类。”）
> * `"I'm not a robot"` / `"Я не робот"`（英语/俄语：“我不是机器人”）

![阶段 2 实景（报告原图）：Malwarebytes 披露的 CustomCaptcha 类 startVerification() 剪贴板注入逻辑源码截图](../assets/report_screenshots/p4_cf/www-malwarebytes-com-c9006818f0_4cc49953.png)

#### 阶段 3：定时切换三步键盘运行弹窗诱导 `Win+R` 粘贴执行并落盘中转

* **行为序列与强迫交互**：
  1. 剪贴板写入完成后，页面立即展开验证步骤框（附带随机 6 位验证码与伪造 Ray ID），配合加载动效与紧迫感倒计时/进度提示引导受害者依次按下 `Win + R`、`Ctrl + V` 与 `Enter`。
  2. 回车执行后，一行式下载器在 `%TEMP%` 生成 `tmp{4 char}.tmp.ps1` 并新建工作目录 `C:\ProgramData\Zooms`（部分变体向 `http://{IP}/dl-callback` 回传宿主机信息），再从 Cloudflare R2 桶或直接 IP 拉取二阶段压缩包或 MSI（如 `libEGL.zip`、`Safe-1.zip`）；在本地实样 `2425a3ad` 中，则先将远端拉取指令写入临时文本文件，再由隐藏窗口且绕过策略的脚本解释器读取求值。
* **真实诱骗原话 / 界面文案**：

> **【本地实样双语三步键盘运行指引（2425a3ad）】**
> * `"Please complete the following CAPTCHA verification:"` / `"Чтобы доказать, что вы не робот:"`（英语/俄语：“请完成以下 CAPTCHA 验证 / 为证明您不是机器人：”）
> * `"1. Press & hold the Windows Key + R."` / `"1. Удерживайте клавишу Windows + R."`（英语/俄语：“1. 按住 Windows 键 + R。”）
> * `"2. In the verification window, press Ctrl + V."` / `"2. В окне проверки нажмите Ctrl + V."`（英语/俄语：“2. 在验证窗口中按 Ctrl + V。”）
> * `"3. Press Enter on your keyboard to finish."` / `"3. Нажмите Enter для завершения."`（英语/俄语：“3. 按 Enter 键完成。”）
> * `"I am not a robot - reCAPTCHA Verification ID: 146820"` / `"Я не робот — ID проверки reCAPTCHA: "`（英语/俄语：“我不是机器人 - reCAPTCHA 验证 ID：146820”）

#### 阶段 4：木马化 Electron 应用、BYOD 驱动杀软与进程镂空落地 StealC

* **行为序列与强迫交互**：
  1. `libEGL.zip` 解压后运行被植入后门的开源通讯应用 `"Franz"`（恶意 `index.js` 通过 `app.setLoginItemSettings` 持久化并读取 `readme.txt` 活动标识 `resiloader-1`），随后向 `completstep[.]com/api/` 发起 POST 请求获取任务文件。
  2. 任务下发 `ssh-add.exe` 及三个伪造 `msys-*.dll` 实现 DLL 侧加载劫持，拉起 `.NET NativeAOT` 混淆加载器 `ResiLoader`（`msys-crypto-3.dll`）。
  3. `ResiLoader` 按 `AtLorenBase` 标记提取并解密内嵌载荷：先释放合法驱动 `pcdhost.sys`（OPSWAT AppRemover 驱动，BYOD 手法）强行终止超 `140` 个 AV/EDR 进程，再借助 `ICMLuaUtil` COM 接口绕过 UAC、在 `C:\ProgramData\Google Update` 写入自启注册表项，最终通过进程镂空注入 `ServiceModelReg.exe` 内存执行 `StealC` 窃密器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **套件化前端混淆与双语动态伪装（含实样 `2425a3ad`）**：
  * `SECURITY GATEWAY` 类模板通过多变量异或混淆掩藏内置指令与六大功能模块；本地实样 `2425a3ad` 源码声明 `<html lang="ru">` 且保留俄语注释 `НАСТРОЙКА КОМАНДЫ (СКРЫТАЯ)`（隐藏命令配置），借助公共图标接口与字体库实现零本地图像依赖，并利用临时文件中转读写规避单行命令特征匹配。
* **木马化合法应用与 BYOD 致盲架构**：
  * 二阶段放弃直接投递裸窃密器，转而依托 R2 白域与受信任的 Electron 应用外壳调度动态下载的 DLL 劫持组件，再结合 `.NET NativeAOT` 编译加壳与签名第三方驱动（BYOD）清除端点防护并镂空系统进程执行 `StealC`。
* **防御缓解要点**：围绕初始访问、用户执行与防御规避三大战术，拦截浏览器针对 `navigator.clipboard` 或剪贴板 `copy` 事件劫持后的跨进程运行框启动行为；对 `C:\ProgramData\Zooms`、`Google Update` 非常规可执行释放、非白名单签名驱动（`pcdhost.sys`）加载以及 `ssh-add.exe` 异常路径侧加载与 `ServiceModelReg.exe` 内存镂空实施重点监控。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Fake Google & Cloudflare Verification Spreads Malware](https://www.malwarebytes.com/blog/threat-intel/2026/07/fake-google-and-cloudflare-verification-pages-spread-multiple-malware-families)
* **真实下载样本**：
  * MalwareBazaar 在野样本 `ClickFix-Cloudflare`（SHA-256：`2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c`）：[bazaar.abuse.ch/sample/2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c/](https://bazaar.abuse.ch/sample/2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c/)
  * 本地样本总库路径（原始归档）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-Cloudflare_2425a3adb4c1_2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.zip`
  * 本地样本总库路径（解包载荷）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-Cloudflare_2425a3adb4c10c34.html`
  * 关联本地样本剖析档案：`[sample] ClickFix_CloudflareWinR_2425a3ad.md`
