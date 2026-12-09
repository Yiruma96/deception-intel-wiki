# [事件] 伪造GitHub仓库Issue评论区安全漏洞与构建修复指引诱导开源开发者运行Lumma窃密器案

* **攻击类型**：开源社区协作评论区伪装修复诱导（GitHub Issue 钓鱼评论）与 GitHub Release 可信存储滥用（投递加密补丁包与伪装构建工具链植入窃密木马）
* **活跃时间与地区**：2024 年 8 月下旬集中爆发（Issue 评论区波次；Trend Micro 追踪关联 GitHub Release 投递波次持续至 2024 年 12 月—2025 年 1 月） · 全球开源开发者与软件工程群体 · 据逆向工程师 Nicholas Sherlock 向 BleepingComputer 披露，仅 **3 天内** GitHub 上即出现**超过 29,000 条**伪装成漏洞/问题修复建议的恶意评论；此前关联团伙 Stargazer Goblin 曾利用 **超过 3,000 个虚假 GitHub 账号**构建恶意软件分发即服务（DaaS）。
* **涉事软件与样本**：
  * **受波及社区与伪装场景**：GitHub 开源项目 Issue 讨论区（最早由 Rust 库 `teloxide` 贡献者 Andrey Brusnik 在连续收到 5 条同类评论后公开预警）；关联波次还通过被入侵的合法 WordPress 等老旧网站（部分域名自 1999 年起活跃）跳转至 GitHub Releases
  * **恶意家族**：Lumma Stealer（主载荷）、SectopRAT、Vidar、Cobeacon（关联集群复合投递）
  * **涉案账号、外链、压缩包与载荷名称**：
    * GitHub Issue 评论波次：外链托管于 `mediafire.com` 或 `bit.ly` 短链；下载文件 `fix.zip`（统一解压密码 `"changeme"`），内含伪装编译工具可执行文件 `x86_64-w64-ranlib.exe` 及多个配套 DLL
    * GitHub Release 投递波次（Trend Micro 追踪为 Water Kurita，与 Stargazer Goblin 高度重叠）：恶意账号 `github[.]com/magupdate`（2024-12-04 注册）、`github[.]com/yesfound/`（2024-12-11 注册）、`viewfilenow/Downloadnew`、`down4up/44`、`zabdownload`、`g1lsetup`、`down7/Settingup`、`JF6DEU/vrc121`、`dowwnloader/FileSetup`、`kopersparan/Downloadable`、`mp3andmovies/installer`
    * 初始载荷与签发证书：`Pictore.exe`、`App_aeIGCY3g.exe`（分别曾由 `ConsolHQ LTD` 于 2024-12-06 及 `Verandah Green Limited` 于 2024-12-12 签署，后均被吊销）、`Squarel_JhZjXa.exe`、`NanoPhanoTool.exe`、`QilawatProtone.exe`、`NativeApp_G5L1NHZZ.exe`、`X-essentiApp.exe`、`NativeApp_azgEO1k4.exe`、`NativeApp_01C02RhQ.exe`、`Paranoide.exe`、`AevellaAi.2.exe`
    * 派生二次载荷：`PillsHarvest.exe`、`BelfastProt.exe`、`HumanitarianProvinces.exe`、`Scielfic.exe`（SectopRAT）；`DesignersCrawford.exe`（Vidar）；`ResetEngaging.exe`（Lumma Stealer 变体）
    * 跳转页与 C2 基础设施：被入侵跳转域名（含 `*page*` 路径特征及 `/img/dwn.jpg`、`/pro.php`、`/sleep.php`），如 `eaholloway[.]com/updatepage333`、`afterpm[.]com/pricedpage/`、`compass-point-yachts[.]com/nicepage77/pro77.php`；C2 节点 `192[.]142[.]10[.]246:80`、`192[.]178[.]54[.]36:443`、`84[.]200[.]24[.]26:80`、`91[.]202[.]233[.]18:9000`（SectopRAT）、`5[.]75[.]212[.]196:443` 与 `ikores[.]sbs`（Vidar）、`lumdukekiy[.]shop` 与 `klipcatepiu0[.]shop/int_clp_sha[.]txt`（Lumma 变体）
  * **关键样本 SHA-256 哈希（Trend Micro VirusTotal 核验）**：
    * `Pictore.exe`：`de6fcdf58b22a51d26eacb0e2c992d9a894c1894b3c8d70f4db80044dacb7430`
    * `App_aeIGCY3g.exe`：`afdc1a1e1e934f18be28465315704a12b2cd43c186fbee94f7464392849a5ad0`
    * `Squarel_JhZjXa.exe`：`b87ff3da811a598c284997222e0b5a9b60b7f79206f8d795781db7b2abd41439`
    * `NanoPhanoTool.exe`：`cd207b81505f13d46d94b08fb5130ddae52bd1748856e6b474688e590933a718`
    * `QilawatProtone.exe`：`823d37f852a655088bb4a81d2f3a8bfd18ea4f31e7117e5713aeb9e0443ccd99`
    * `NativeApp_G5L1NHZZ.exe`：`380920dfcdec5d7704ad1af1ce35feba7c3af1b68ffa4588b734647f28eeabb7`
    * `X-essentiApp.ex_` / `X-essentiApp.exe`：`d8ae7fbb8db3b027a832be6f1acc44c7f5aebfdcb306cd297f7c30f1594d9c45`
    * `NativeApp_azgEO1k4.exe`：`15b195152a07bb22fec82aa5c90c7ff44a10c0303446ce11f683094311a8916b`
    * `NativeApp_01C02RhQ.exe`：`800c5cd5ec75d552f00d0aca42bdade317f12aa797103b9357d44962e8bcd37a`
    * `Paranoide.exe`：`5550ea265b105b843f6b094979bfa0d04e1ee2d1607b2e0d210cd0dea8aab942`
    * `AevellaAi.2.exe`：`3e8ef8ab691f2d5b820aa7ac805044e5c945d8adcfc51ee79d875e169f925455`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（大规模僵尸账号刷屏 GitHub Issue 评论区与被入侵站跳转）

* **行为序列与强迫交互**：
  1. **批量自动化在 GitHub Issue 下精准投放「修复评论」**：2024 年 8 月底，攻击者操控大量虚假或被盗 GitHub 账号，在 3 天内针对全网海量开源项目的 Issue 讨论区疯狂发布超过 29,000 条评论（仅 Rust 库 `teloxide` 的维护者就一次性收到 5 条同类恶意评论）。
  2. **利用开发者工单邮件通知机制触达目标**：由于 GitHub Issue 评论会自动向仓库维护者与提问开发者发送官方邮件通知，目标开发者在排查报错或安全问题时，极易在讨论区界面误信「热心社区贡献者」给出的针对性解决方案。
  3. **GitHub Release 可信基建协同分流（Trend Micro 关联发现）**：另一条平行分发分支利用被入侵的合法 WordPress 等站点（注入 `/img/dwn.jpg` 下载按钮图及 `/pro.php`、`/sleep.php` 重定向脚本），将访问者引导至新建 GitHub 账号下的 Releases 页面，利用 `objects.githubusercontent[.]com` 生成有效期仅 300 秒（`X-Amz-Expires=300`）的合法 AWS S3 预签名下载链接投递带窃取证书的恶意安装包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意 GitHub 评论伪装成针对他人技术提问或项目 Bug 的现成修复方案（"fake fixes to other people's questions"），以社区答疑或修复补丁口吻引导开发者下载其提供的压缩包以解决当前问题。

#### 阶段 2：诱导下载加密补丁压缩包（绕过云盘与终端静态扫描）

* **行为序列与强迫交互**：
  1. **引导跳转外部网盘或短链下载**：开发者点击 GitHub 评论中的 `bit.ly` 短链或 `mediafire.com` 网盘链接后，进入名为 `fix.zip` 的文件下载页。
  2. **加密压缩包对抗静态查杀**：攻击者刻意将 `fix.zip` 设置为密码保护压缩包，并在评论文本中直接附上统一解压口令 `"changeme"`。由于压缩包处于加密状态，邮件网关、浏览器下载保护及 GitHub 自身的内容安全扫描无法直接解析包内可执行载荷。
  3. **伪装 GCC/MinGW 工具链命名**：解压 `fix.zip` 后，目录中除若干配套 DLL 文件外，主可执行文件特意命名为高度贴近开源编译环境的可信名称 `x86_64-w64-ranlib.exe`（仿冒 GNU binutils 跨平台归档索引工具 `ranlib`）。
* **真实诱骗原话 / 界面文案**：

> **【评论区解压口令】**
> * `"changeme"`（BleepingComputer 核验所有恶意评论中用于解锁 `fix.zip` 的统一压缩包密码）
>
> **【原文转述话术】**
> * 评论明确告知开发者前往 `mediafire.com` 或 `bit.ly` 链接下载压缩包（`fix.zip`），并使用密码 `"changeme"` 解压后运行其中的修复程序（`x86_64-w64-ranlib.exe`）。

#### 阶段 3：端内强迫交互（开发者手动输入密码解压并运行伪装修复工具）

* **行为序列与强迫交互**：
  1. **手动输入口令解锁载荷**：开发者依照 GitHub 评论指引，在本地开发机输入密码 `"changeme"` 解压 `fix.zip`。
  2. **绕过浏览器/Mark-of-the-Web 拦截运行**：开发者误以为 `x86_64-w64-ranlib.exe` 是修复编译或依赖报错的工具链组件，主动双击或在开发终端中启动该二进制程序。在 GitHub Release 分支中，开发者则是直接从带有有效（后被吊销）企业代码签名（ConsolHQ LTD / Verandah Green Limited）的 GitHub 资产下载并运行 `Pictore.exe` 等文件。

#### 阶段 4：Lumma Stealer 静默窃密、多家族复合投递与持久化收割

* **行为序列与强迫交互**：
  1. **全量浏览器与加密资产文件收割（Lumma Stealer）**：`x86_64-w64-ranlib.exe` 运行后即刻启动 Lumma Stealer，全面窃取 Google Chrome、Microsoft Edge、Mozilla Firefox 及其他 Chromium 内核浏览器的 Cookie、凭据、保存密码、信用卡数据与浏览历史；同时定向扫描开发机磁盘上的加密货币钱包、私钥及敏感文本/文档（包括 `seed.txt`、`pass.txt`、`ledger.txt`、`trezor.txt`、`metamask.txt`、`bitcoin.txt`、`words`、`wallet.txt`、`*.txt` 与 `*.pdf`），打包后外传至攻击者服务器。
  2. **多家族级联投递与持久化（Trend Micro MDR 关联还原）**：
     * 初始样本 `Pictore.exe` 释放 `nsis7z.dll` 与 `app-64.7z` 至临时目录并伪装为 Electron/Chromium 应用（调用 `--service-sandbox-type=none`、`--disable-features=SpareRendererForSitePerProcess` 探测 GPU 以识别沙箱，并通过 `setupact.log` 与 `%COMPUTERNAME%.%USERDNSDOMAIN%` 侦察环境），随后将系统指纹 Base64 编码外传至 `192[.]142[.]10[.]246/login.php`；
     * **SectopRAT 级联释放**：落地 `HumanitarianProvinces.exe` 等样本，在 `%TEMP%` 生成大量随机词目录（如 `Now`、`Signup`、`Advertiser` 等），通过 `copy /b` 将多个碎片文件拼装为 `t` 并使用 `Denmark.com`（实为 `AutoIt3.exe`）执行，借助 `RegAsm.exe` 注入进程通信 `91[.]202[.]233[.]18:9000`，同时写入启动项快捷方式 `Startup\HealthPulse.url`（拉起 `HealthPulse.js` → `HealthPulse.scr`）及 5 分钟轮询计划任务 `Lodging`（`wscript //B` 运行 `Quantifyr.js`）；
     * **Vidar 级联窃密**：落地 `DesignersCrawford.exe`（利用 `Privilege.com` 驱动），以 `--remote-debugging-port=9223` 远程调试模式启动 Chrome 读取数据，窃取 Discord LevelDB、Chrome/Edge/Firefox 数据及 Microsoft OneDrive 同步文件暂存至 `C:\ProgramData\S2VKXL68GLN7\`，外传至 `5[.]75[.]212[.]196:443` / `ikores[.]sbs` 后执行 `timeout /t 10 & rd /s /q` 自毁清理痕迹；
     * **Lumma 变体二次拉取**：落地 `ResetEngaging.exe`（`Fabric.com V`），查询 `lumdukekiy[.]shop` 窃取 Chrome 用户数据并生成临时脚本 `GZ7BLVTR7HDJSNI8Z66BYYANMD.ps1` 从 `klipcatepiu0[.]shop/int_clp_sha[.]txt` 下载解压更多载荷。

---

### 真实样本静态逆向与代码对抗特征

* **杀软进程侦察与 AutoIt3 碎片文件拼装（Trend Micro Table 2）**：
  SectopRAT / Vidar 加载器将 `Signup` 重命名为 `Signup.cmd` 后执行以下侦察与拼接逻辑，先检测安全软件进程再将分散在十余个随机文件夹的碎片二进制合并为载荷 `t`：
  ```bat
  tasklist | findstr /I "wrsa opssvc"
  tasklist | findstr "AvastUI AVGUI bdservicehost nsWscSvc ekrn SophosHealth"
  cmd /c md 201626
  findstr /V "LOCKLANESTHICKCAPTAINSPOTCMSFAVOURITEASSESSED" Advertiser
  cmd /c copy /b ..\Sen + ..\Silver + ..\Reprints + ..\Cheats + ..\Gift + ..\Openings + ..\Rwanda + ..\Statutory + ..\Schema + ..\Baghdad + ..\Inventory + ..\Recommend + ..\Earn + ..\Eternal + ..\Access t
  Denmark.com t
  choice /d y /t 5
  ```
* **持久化机制（Trend Micro 实证命令）**：
  * **Startup `.url` 链式触发**：
    ```bat
    cmd /k echo [InternetShortcut] > "C:\Users\<username>\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\HealthPulse.url" & echo URL="C:\Users\<username>\AppData\Local\WellnessPulse Solutions\HealthPulse.js" >> "C:\Users\<username>\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\HealthPulse.url" & exit
    ```
  * **每 5 分钟轮询计划任务**：
    ```bat
    cmd /c schtasks.exe /create /tn "Lodging" /tr "wscript //B 'C:\Users\<username>\AppData\Local\Innovative Analytics Solutions\Quantifyr.js'" /sc minute /mo 5 /F
    ```
* **Chromium 沙箱探测与无头调试窃密（Trend Micro Table 1 & Vidar）**：
  * `Pictore.exe` 衍生带 `--service-sandbox-type=none` 与 `--disable-features=SpareRendererForSitePerProcess` 参数的子进程读取 GPU Vendor/Device ID 识别虚拟化分析环境；
  * `Vidar` 通过 `"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9223 --profile-directory="Default"` 开启远程调试端口以接管并提取浏览器会话，完成后利用 `cmd.exe /c timeout /t 10 & rd /s /q "C:\ProgramData\S2VKXL68GLN7" & exit` 延时擦除暂存目录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub comments abused to push password stealing malware masked as fixes - BleepingComputer](https://www.bleepingcomputer.com/news/security/github-comments-abused-to-push-password-stealing-malware-masked-as-fixes)
  * [Lumma Stealer's GitHub-Based Delivery Explored via MDR - Trend Micro](https://www.trendmicro.com/en_us/research/25/a/lumma-stealers-github-based-delivery-via-mdr.html)
