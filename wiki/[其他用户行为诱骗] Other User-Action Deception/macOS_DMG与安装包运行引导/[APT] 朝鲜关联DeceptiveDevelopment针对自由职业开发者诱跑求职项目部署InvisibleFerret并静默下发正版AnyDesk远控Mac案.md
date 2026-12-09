# [APT] 朝鲜关联DeceptiveDevelopment针对自由职业开发者诱跑求职项目部署InvisibleFerret并静默下发正版AnyDesk远控Mac案

* **攻击类型**：高危权限诱导 · 伪造招聘面试与技术考核诱饵部署双阶段窃密后门（`BeaverTail` + `InvisibleFerret`）并滥用合法商业远控软件（`AnyDesk`）持久化接管
* **活跃时间与地区**：至少自 2023-11 起持续活跃（ESET 自 2024 年初跟踪至 2025-02，期间于 2024-08 观测到 JS 加载器化及单文件版 `InvisibleFerret` 更新，2024-12 观测到独立键盘/剪贴板模块 `mlip`，2025-02-20 公开披露；关联本地武器化 `AnyDesk` MSI 样本捕获于 2026-02-13）· 全球无差别覆盖（观测到数百名受害者，横跨 macOS、Windows、Linux 三大平台，重点锁定加密货币与 DeFi 自由职业开发者；已捕获攻击对话均为英语）
* **涉事软件与样本**：
  * 恶意家族：`BeaverTail`（ESET 检出名 `JS/Spy.DeceptiveDevelopment.A`、`Win64/DeceptiveDevelopment.A`）与 `InvisibleFerret`（`Python/DeceptiveDevelopment.A/B/C`、`PowerShell/DeceptiveDevelopment.A`）
  * 滥用招聘与代码平台：LinkedIn、Upwork、Freelancer.com、We Work Remotely、Moonlight、Crypto Jobs List；GitHub、GitLab、Bitbucket
  * 伪装工程与仿冒会议软件：
    * 篡改求职/加密项目仓库：`Website-Test`（`Hiring-Main-Support`）、`casino-template-paid`（`bmstore`）、`guru-challenge`（`Chiliz-Guru`）、`casino-demo`（`casinogamedev`）、`baseswap_ver_4`（`artemreinv`）、`point`（`freebling-v3`）、`metaverse-backend`（`metaverse-ritech`）、`Blockchain-game`、`lisk-parknetwork`（`MariaMar1809`）、`3DWorld-tectera-beta`，以及冒名仓库 `Lumanagi-Dex`（`LUMANAGI-LLC`）、`DARKROOM-NFT`（`DarkRoomAg`）、`DarkRoom`（`WonderKiln-Inc`）
    * 仿冒视频会议站点与木马应用：`mirotalk[.]net` 与镜像站 `ipcheck[.]cloud`（仿冒合法 `sfu.mirotalk.com` 的 MiroTalk）、`FreeConference`（木马化安装包 `FCCCall.exe`）
  * 滥用合法远控软件：`AnyDesk`（`InvisibleFerret` 的 `adc` 模块在受害终端部署正版客户端并写入预设无人值守密码配置）
  * C2 基础设施：常托管于 RouterHosting（现 Cloudzy）、Stark Industries Solutions、Pier7ASN；披露 IP 包括 `95.164.17[.]24`、`185.235.241[.]208`、`147.124.214[.]129`、`23.106.253[.]194`、`147.124.214[.]237`、`67.203.7[.]171`、`45.61.131[.]218`、`135.125.248[.]56`；HTTP C2 常用端口 `1224`/`1244`（偶用 `80`/`3000`），Socket 常用 `1245`（偶用 `80`/`2245`/`3001`/`5000`/`5001`）
  * 核心哈希与本地样本归档：
    * ESET 报告 IoC（SHA-1）：`FCCCall.exe`（`48E75D6E2BDB2B00ECBF4801A98F96732E397858`）、`setupTest.js`（`01C0D61BFB4C8269CA56E0F1F666CBF36ABE69AD`）、`tailwind.config.js`（`2E3E1B95E22E4A8F4C75334BA5FC30D6A54C34C1`）、`admin.model.js`（`8FECA3F5143D15437025777285D8E2E3AA9D6CAA`）、`run.js`（`380BD7EDA453487CF11509D548EF5E5A666ACD95`）、`.npl`（`6F049D8A0723DF10144CB51A43CE15147634FAFE`）、`pay.py`（`EC8B6A0A7A7407CA3CD18DE5F93489166996116C`、`BA1A54F4FFA42765232BA094AAAFAEE5D3BB2B8C`）、`pay_u2GgOA8.py`（`F6517B68F8317504FDCD415653CF46530E19D94A`）、`bow.py`（`3F8EF8649E6B9162CFB0C739F01043A19E9538E7`、`7C5B2CAFAEABBCEB9765D20C6A323A07FA928624`）、`adc.py`（`5F5D3A86437082FA512B5C93A6B4E39397E1ADC8`）、`conf.ps1`（`7C8724B75BF7A9B8F27F5E86AAC9445AAFCCB6AC`）
    * 关联本地在野样本（Windows 同类商业远控武器化 MSI 实样 `4cd54f.msi`，6,781,440 B）：SHA-256 `a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c` | 本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AnyDesk-Weaponized-MSI_a34d832b1049_a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AnyDesk-Weaponized-MSI_a34d832b104926cc.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造招聘猎头接触与私有代码库定向投毒

* **行为序列与强迫交互**：
  1. 朝鲜关联攻击集群 `DeceptiveDevelopment` 在 LinkedIn、Upwork、Freelancer.com、We Work Remotely、Moonlight 与 Crypto Jobs List 等平台伪造或盗用高关注度职业账号，冒充企业招聘官或项目雇主，主动联系自由职业开发者（尤以加密货币与区块链开发者为主）或发布虚假职位。
  2. 攻击者以“求职编程考核（Hiring Challenge）”或“付费协助修复线上 Bug”为由，索取候选人的代码平台账号或邮箱，随后将其拉入 GitHub、GitLab 或 Bitbucket 私有仓库（借私有访问限制规避安全研究员扫描；部分项目属于求职挑战、区块链游戏或加密赌博演示）。
  3. 另一并行入口为邀请候选人参加线上面试，并引导其点击伪造视频会议网站（如克隆正版 `sfu.mirotalk.com` 的 `mirotalk[.]net` 或 `FreeConference` 仿冒页）下载专用会议客户端。
* **真实诱骗原话 / 界面文案**：

> **【仿冒视频会议钓鱼页按钮文案】**
> * `"Join Room"`（加入房间 —— `mirotalk[.]net` 仿冒网站触发原生 `BeaverTail` 恶意会议软件下载的核心按钮）
>
> **【原文转述话术】**
> * 假冒招聘官在英语对话中要求求职者完成编码测试（如为现有项目新增功能或有偿修复 Bug），请其先提供代码托管平台账号 ID 或邮箱以获取私有仓库权限，并要求在本地下载、编译运行项目进行测试；或邀请其点击指定链接下载面试所需的远程会议软件。

![阶段 1 实景（报告原图）：DeceptiveDevelopment 全球跨平台受害者分布热力图](../../assets/report_screenshots/p1_perm/www-welivesecurity-com-717041f0d5_6fa26b46.png)

#### 阶段 2：端内执行诱饵触发 `BeaverTail` 浏览器与钱包凭据窃密

* **行为序列与强迫交互**：
  1. 受害者在本地 macOS、Linux 或 Windows 开发环境中构建运行求职代码包（恶意代码常藏于与考核任务无关的后端文件中，附加在超长注释行末尾使 GitHub 默认不换行的编辑器将其推至屏幕可视区之外），或运行木马化会议客户端 `FCCCall.exe` 等原生版 `BeaverTail`。
  2. `BeaverTail` 启动后立即扫描 Chrome、Edge、Opera、Brave 等浏览器中安装的加密钱包扩展（早期针对 MetaMask、BNB Chain、Coinbase、TronLink、Phantom、Ronin、Coin98、Crypto.com 等 9 个扩展 ID，2024 年 8 月新版扩充 Kaia、Rabby、Argent X、Exodus Web3 等），打包扩展目录下的 `.ldb` 与 `.log` 文件。
  3. 同步提取 Solana 私钥文件（`~/.config/solana/id.json`）、macOS 钥匙串（`/Library/Keychains/login.keychain`）、Linux 密钥环（`~/.local/share/keyrings/`）及 Firefox 登录库（`key3.db`、`key4.db`、`logins.json`），连同受害者唯一标识、主机名与时间戳一并 POST 至 C2 `/uploads` 端点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗话术（恶意逻辑依托求职项目构建或伪装会议程序在后台静默执行）。

#### 阶段 3：拉取独立 Python 环境并部署模块化后门 `InvisibleFerret`

* **行为序列与强迫交互**：
  1. `BeaverTail` 完成首轮凭据外传后，从 C2 下载独立 Python 运行环境压缩包 `p2.zip`（端点 `/pdown`），并将加密的 `InvisibleFerret` 主加载器（端点 `/client/<campaign_ID>`）写入用户主目录隐藏文件 `.npl` 中拉起执行。
  2. 主模块（`.npl`）向 `/payload/<campaign_ID>` 拉取 `pay` 模块保存至 `~/.n2/pay`（在非 macOS 平台上同步拉取 `bow` 浏览器窃密模块至 `~/.n2/bow`；2024 年 8 月起合并为单一大脚本并新增 `gType` 二级活动标识）。
  3. `pay` 模块自动采集系统 UUID、系统版本、用户名、内网 IP 及通过 `http://ip-api.com/json` 解析的公网地理位置，提交至 `/keys`，同时建立基于 JSON 指令的 TCP 反向 Shell 监听 8 类远控指令（含 `ssh_obj` 执行系统命令、`ssh_upload`/`ssh_env` 经 FTP 打包窃取含 `secret`/`wallet`/`private`/`password` 字样文件、`ssh_kill` 强杀 Chrome/Brave 解锁数据库、`ssh_zcp` 搜刮 88 款钱包与密码管理器扩展及 1Password/Dashlane/Electrum/Atomic/Exodus 数据回传 Telegram 与 FTP）。
  4. `bow` 模块提取 Chromium 系浏览器（Chrome、Brave、Opera、Yandex、Edge）的 `LoginData.db` 与 `webdata.db`（含已保存信用卡数据），在 macOS 上调用系统 `security` 工具（Linux 使用 `secretstorage`，Windows 读取 `Local State`）获取解密密钥还原明文后上传 `/keys`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默下发并配置正版 `AnyDesk` 建立持久化图形桌面远控

* **行为序列与强迫交互**：
  1. 由于 `BeaverTail` 与 `InvisibleFerret` 本身未设置常规自启动驻留项，攻击者通过后门指令 `ssh_any` 下载并执行 `adc` 模块，专门部署商业远程桌面管理软件 **`AnyDesk`** 作为整条攻击链唯一的持久化与交互控制通道。
  2. 模块检查目标主机是否已安装 `AnyDesk`；若无，则直接从 C2（`http://<C&C_IP>:<port>/anydesk.exe` 等对应平台正版二进制）下载官方程序至用户主目录。
  3. 随后直接篡改 `AnyDesk` 配置文件（失败时生成并运行 PowerShell 脚本 `conf.ps1`），向配置写入攻击者硬编码的无人值守访问密码哈希、密码盐（password salt）及令牌盐（token salt），强行重启 `AnyDesk` 进程加载新配置后自删除 `adc` 脚本。
  4. 借助持有合法厂商数字签名的正版 `AnyDesk` 身份规避杀软查杀，并在获得系统桌面会话、屏幕录制与辅助控制权限后实现长期免确认远程接管（2026-02 捕获的关联 Windows 武器化 MSI 实样 `4cd54f.msi` 更直接将正版 `AnyDesk` 与 Advanced Installer 自定义动作 `PowerShellScriptLauncher.dll` 捆绑，安装界面以葡语伪装补丁向导诱导用户点击提权，同步配置无人值守远控）。
* **真实诱骗原话 / 界面文案**：

> **【关联武器化 AnyDesk MSI 实样界面向导文案（巴西葡萄牙语）】**
> * `"Bem vindo ao [ProductName] Patch [Wizard]"`（欢迎使用 [ProductName] 补丁 [向导] —— 2026-02 在野武器化 `AnyDesk` MSI 安装包 `4cd54f.msi` 向用户呈现的补丁更新向导文案）

---

### 真实样本静态逆向与代码对抗特征

* **反审阅隐匿与多层编码混淆（ESET 逆向实证）**：
  * **超长行注释视觉隐藏**：攻击者在看似正常的项目后端源码末尾，先填充超长无害注释，再将单行恶意加载代码置于行尾；GitHub 网页端默认关闭自动换行，审阅者难以在不横向滚动的情况下察觉尾部的 `BeaverTail` 载荷。
  * **IP 与字符串拆分混淆**：早期 JS 版 `BeaverTail` 将 C2 IP 与端口拆分为三段调序后进行 Base64 编码，并在其他敏感串前插入哑字符（dummy character）干扰自动化解码；`InvisibleFerret` 模块则采用 4 字节 XOR 密钥前置 + Base64 编码，运行期解码后通过 `exec` 动态执行，单个文件传输指令 `ssh_sfile` 采用硬编码密钥 `G01d*8@(` 对非 `.zip`/`.rar`/`.pdf` 文件执行异或后经 FTP 外传。
* **Node.js C2 服务端 9 组标准化 API 端点**：
  ```text
  /pdown                    # 下发独立 Python 运行环境 (p2.zip)
  /uploads                  # 接收 BeaverTail 窃取的浏览器/钱包扩展数据
  /client/<campaign_ID>     # 下发 InvisibleFerret 主加载器 (.npl)
  /payload/<campaign_ID>    # 下发信息收集与反向 Shell 模块 (.n2/pay)
  /brow/<campaign_ID>       # 下发浏览器口令与银行卡窃密模块 (.n2/bow)
  /adc/<campaign_ID>        # 下发 AnyDesk 部署与无人值守配置模块 (.n2)
  /mclip/<campaign_ID>      # 下发针对 chrome.exe/brave.exe 的定点按键与剪贴板模块 (.n2/mlip)
  /keys                     # 接收系统指纹、地理位置及浏览器解密后凭据
  /api/clip                 # 接收 mlip 模块窃取的定点按键与剪贴板数据
  ```
* **关联本地武器化 AnyDesk MSI 实样（`a34d832b104926cc`）字节级实证**：
  * 该 6,781,440 字节 OLE2 MSI（`4cd54f.msi`）经字节复核包含 `ProductNameAnyDesk`、Advanced Installer `AI_*` 属性、`MSCF` CAB 数据流及自定义动作模块 `PowerShellScriptLauncher.dll`（含自定义动作 `RunPowerShellScript`、`RunPowerShellFileScript`、`RestartElevated`），通过正版商业远控外壳与内嵌提权脚本动作结合，完成远控权限落地。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DeceptiveDevelopment Targets Freelance Developers on macOS/Windows/Linux with BeaverTail, InvisibleFerret & Legitimate AnyDesk - ESET Research](https://www.welivesecurity.com/en/eset-research/deceptivedevelopment-targets-freelance-developers)
* **真实下载样本**：
  * 关联商业远控武器化实样 `AnyDesk-Weaponized-MSI` / `4cd54f.msi`（MalwareBazaar 2026-02-13，SHA-256：`a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c`）| 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AnyDesk-Weaponized-MSI_a34d832b1049_a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AnyDesk-Weaponized-MSI_a34d832b104926cc.msi`
