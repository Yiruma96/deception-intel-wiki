# [APT] TraderTraitor伪装加密货币智能套利桌面端诱导手动安装盗取巨额资产案

* **攻击类型**：高危权限诱导 · 社交媒体高薪招聘定向鱼叉钓鱼，诱导下载带 Apple/NSIS 安装形态的 Electron 伪装量化交易桌面应用，借软件激活注册与检查更新流程投递远控木马盗窃加密资产
* **活跃时间与地区**：2020 年至 2022 年 4 月（FBI、CISA 与美国财政部于 2022-04-18 联合发布 `AA22-108A` 安全通告）；面向全球区块链与加密货币机构，重点针对加密货币交易所、DeFi 协议、Play-to-Earn 链游、加密交易公司、风投基金及高净值持币/NFT 个人，精准投放至系统管理员与 DevOps/软件研发人员。
* **涉事软件与样本**：
  * **攻击组织**：TraderTraitor（美国政府归因于朝鲜国家级 APT 组织，业界追踪名为 Lazarus Group、APT38、BlueNoroff、Stardust Chollima）
  * **伪装交易软件与官网**：
    * `DAFOM`（`dafom[.]dev`，IP `45.14.227[.]58`，伪装加密货币投资组合应用，`DAFOM-1.0.0.dmg`；Apple Team ID：`W58CYKFH67`，证书已吊销）
    * `TokenAIS`（`tokenais[.]com`，IP `199.188.103[.]115`，伪装 AI 加密交易组合应用，`TokenAIS.app.zip`；Apple Team ID：`RN4BTXA4SA`，证书已吊销）
    * `CryptAIS`（`cryptais[.]com`，IP `82.102.31.14`，伪装 AI 加密交易组合应用，`CryptAIS[.]dmg`；Apple Team ID：`CMHD64V5R8`，证书已吊销）
    * `AlticGO`（`alticgo[.]com`，IP `108.170.55[.]202`，Windows NSIS 安装包 `AlticGO.exe`、`AlticGO_R.exe`）
    * `Esilet`（`esilet[.]com`，IP `104.168.98[.]156`，伪装实时币价与预测工具，`Esilet.dmg`）
    * `CreAI Deck`（`creaideck[.]com`，IP `38.132.124[.]161`，伪装 AI 与深度学习平台）
  * **二阶段远控家族与 C2**：`Manuscrypt` 定制远控木马（macOS 与 Windows 变体）；C2 域名包括 `aideck[.]net/board.php` 及多个被入侵的合法 WordPress 站点（`greenvideo[.]nl`、`dafnefonseca[.]com`、`haciendadeclarevot[.]com`、`sche-eg[.]org`、`www.vinoymas[.]ch`、`infodigitalnew[.]com`）
  * **样本 SHA-256 哈希**：
    * `DAFOM-1.0.0.dmg`：`60b3cfe2ec3100caf4afde734cfd5147f78acf58ab17d4480196831db4aa5f18`
    * `TokenAIS.app.zip`：`5b40b73934c1583144f41d8463e227529fa7157e26e6012babd062e3fd7e0b03`
    * `CryptAIS[.]dmg`：`f0e8c29e3349d030a97f4a8673387c2e21858cccd1fb9ebbf9009b27743b2e5b`
    * `AlticGO.exe` / `AlticGO_R.exe`：`765a79d22330098884e0f7ce692d61c40dfcf288826342f33d976d8314cfd819`、`e3d98cc4539068ce335f1240deb1d72a0b57b9ca5803254616ea4999b66703ad`、`8acd7c2708eb1119ba64699fd702ebd96c0d59a66cba5059f4e089f4b0914925`
    * `Esilet.dmg`：`9ba02f8a985ec1a99ab7b78fa678f26c0273d91ae7cbe45b814e6775ec477598`
    * `Esilet` 投放的 `Manuscrypt`（macOS）：`9d9dda39af17a37d92b429b68f4a8fc0a76e93ff1bd03f06258c51b73eb40efa`（`Esilet-tmpzpsb3`）、`dced1acbbe11db2b9e7ae44a617f3c12d6613a8188f6a1ece0451e4cd4205156`（`Esilet-tmpg7lpp`）
    * `CreAI Deck` 关联 `Manuscrypt`：`867c8b49d29ae1f6e4a7cd31b6fe7e278753a1ba03d4be338ed11fd1efc7dd36`（`win32.bin`）、`89b5e248c222ebf2cb3b525d3650259e01cf7d8fff5e4aa15ccd7512b1e63957`（`darwin64.bin`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台高薪招聘定向鱼叉接触

* **行为序列与强迫交互**：
  1. 攻击者在多种社交与通讯平台上向区块链及加密货币企业的系统管理员、软件开发及 DevOps 工程师大规模发送高度定制的鱼叉钓鱼消息。
  2. 消息常伪装为行业招聘邀约，开出高薪职位诱饵，引导目标下载并试用指定的加密货币交易、价格预测或智能套利工具作为入职/评估环节。
* **真实诱骗原话 / 界面文案**：原文未披露聊天私信的逐字原话，但明确记录话术核心为仿冒高薪招聘邀约以诱使目标下载恶意加密交易应用。

#### 阶段 2：诱导访问现代感官网并手动安装签名桌面应用

* **行为序列与强迫交互**：
  1. 受害者点击链接访问设计精良、极具现代感的伪装官网（如 `cryptais[.]com`、`tokenais[.]com`、`dafom[.]dev`、`esilet[.]com`、`alticgo[.]com`），浏览其宣称的 AI 量化交易、实时币价预测或投资组合管理功能。
  2. 根据自身操作系统下载对应的 macOS `.dmg`/`.app.zip` 磁盘映像或 Windows NSIS `.exe` 安装包。
  3. 由于 macOS 变体携带合法签发的 Apple Developer ID 数字签名（Team ID 如 `W58CYKFH67`、`RN4BTXA4SA`、`CMHD64V5R8`），受害者在本地手动挂载磁盘映像拖入应用程序目录或运行 NSIS 安装向导完成部署。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用官网及产品介绍文案】**
> * `"cryptocurrency portfolio application"`（加密货币投资组合应用——DAFOM 宣称定位）
> * `"helps build a portfolio of AI-based trading"`（帮助构建基于人工智能的交易投资组合——TokenAIS 与 CryptAIS 宣称文案）
> * **【原文转述话术】**：`Esilet` 宣称提供实时加密货币价格与价格预测功能；`CreAI Deck` 宣称面向人工智能与深度学习平台。

#### 阶段 3：应用内强制注册激活与同步“检查更新”触发载荷下载

* **行为序列与强迫交互**：
  1. 在 `TokenAIS` 与 `CryptAIS` 等变体中，软件启动后要求受害者先行输入电子邮箱与密码完成账户“注册”（`"register"`），否则无法使用完整功能。
  2. 用户提交邮箱密码交互后，基于 Electron 框架运行的前端逻辑在内部触发名为 `UpdateCheckSync()` 的“检查更新”函数，将用户提交的邮箱及操作系统平台信息通过 HTTP POST 回传至恶意域名的 `/update/` 或 `/oath/checkupdate.php` 接口。
* **真实诱骗原话 / 界面文案**：

> **【应用内注册引导与更新日志提示】**
> * **【原文转述话术】**：`TokenAIS` 与 `CryptAIS` 界面要求用户提供邮箱与密码“注册”账户（`"requires users to 'register' an account by entering an email address and a password to use its features"`）方可使用功能。
> * `"Update Finished"`（更新完成——载荷拉取执行后向终端输出的伪装提示文本）

#### 阶段 4：子进程解密执行 Manuscrypt 后门与链上盗币收割

* **行为序列与强迫交互**：
  1. 服务端下发 JSON 格式响应，Electron 应用内置的 Node.js 代码在内存中使用响应中的密钥以 AES-256（CBC 或 CTR 模式）解密载荷，并将其写入系统临时目录（`os.tmpdir()`）。
  2. 随后通过 `child_process.exec()` 在当前 Electron 应用下派生 Shell 子进程静默执行解密后的 `Manuscrypt` 远控木马。
  3. 攻击者结合受害者环境开展高度定制化的后渗透横向移动，窃取本地钱包私钥或利用其他安全缺口发起欺诈性区块链转账交易；部分案件从初始入侵到完成资产窃取仅耗时一周以内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **基于 Electron/Webpack 的跨平台载荷加载链**：
  * 恶意应用均基于开源加密工具项目二开并由 Electron 与 Webpack 打包，核心恶意逻辑位于 `app.asar` 归档中的 `renderer.prod.js`（由 `update.js` 导出 `UpdateCheckSync()`）。
  * 早期版本（如 `AlticGO`、`Esilet`）直接调用 `node_modules/request/index.js` 访问 `/update/` 并无加密落盘执行；新版（`DAFOM`、`TokenAIS`、`CryptAIS`）向 `/update/` 或 `/oath/checkupdate.php` 发起 HTTP POST 请求，解析服务端返回的键值对 JSON，将 Key 作为 AES-256 密钥（如 `TokenAIS` 使用 CBC 模式与硬编码 IV `!@34QWer%^78TYui`，`CryptAIS` 使用 CTR 模式）解密后写入 `os.tmpdir()` 并经 `child_process.exec()` 拉起。
* **Apple 公证/签名滥用与被入侵合法站点中继**：
  * 多款 macOS 样本分别使用不同 Apple Developer Team ID（`W58CYKFH67`、`RN4BTXA4SA`、`CMHD64V5R8`）签发数字签名以通过系统验证（通告发布时均已被 Apple 吊销）。
  * 二阶段 `Manuscrypt` 载荷（如 `Esilet-tmpzpsb3`、`Esilet-tmpg7lpp`）广泛利用被入侵的第三方合法 WordPress 站点（`wp-content/themes/top.php`、`wp-content/plugins/top.php`）作为 C2 中继节点，降低网络侧域名信誉拦截率。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TraderTraitor: North Korean State-Sponsored APT Targets Blockchain Companies (AA22-108A) - CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-108a)
* 本地真实样本总库归档（SHA-256 `dced1acbbe11db2b9e7ae44a617f3c12d6613a8188f6a1ece0451e4cd4205156`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_dced1acbbe11db2b9e7ae44a617f3c12d6613a8188f6a1ece0451e4cd4205156.zip`
* 本地真实样本总库归档（SHA-256 `9d9dda39af17a37d92b429b68f4a8fc0a76e93ff1bd03f06258c51b73eb40efa`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_9d9dda39af17a37d92b429b68f4a8fc0a76e93ff1bd03f06258c51b73eb40efa.zip`
* 本地真实样本总库归档（SHA-256 `89b5e248c222ebf2cb3b525d3650259e01cf7d8fff5e4aa15ccd7512b1e63957`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_89b5e248c222ebf2cb3b525d3650259e01cf7d8fff5e4aa15ccd7512b1e63957.zip`
