# [APT] Lazarus Contagious Interview 假开发者面试代码库命令执行诱骗

* **攻击类型**：国家级 APT 虚假招聘社工诱骗 · 恶意 NPM 开源代码库执行与跨平台 Qt/Python 后门投递
* **活跃时间与地区**：基础设施自 2022 年 12 月起建立，2023 年 3 月起观测到在野攻击活动，2024 年 7–10 月持续演化出 Qt 跨平台变体 · 全球软件工程、AI、Web3/区块链及加密货币从业者（覆盖 Windows、macOS、Linux 全端，并关联同期在美企寻求远程 IT 岗位的朝鲜 **Wagemole / CL-STA-0241** 行动） · 定量指标：Unit 42 两阶段报告合计披露 **115** 余条核心恶意样本哈希，2024 年新版载荷将目标浏览器加密钱包扩展由 **9** 款扩增至 **13** 款。
* **涉事软件与样本**：
  * **归因团伙**：朝鲜国家级关联威胁集群 **Contagious Interview（Unit 42 追踪代号 `CL-STA-0240`，归因指向 Lazarus 关联活动）**，在 GitHub 协作痕迹上与 **Wagemole（`CL-STA-0241`）** 存在关联
  * **伪装身份与诱饵载体**：LinkedIn 与 X 假招聘官人设 **`Onder Kayabasi`（Önder Kayabaşı）**；GitHub 恶意代码仓库（如账户 `brainjobs35` 名下 `react-ecommerce`、含混淆 `config/ServiceWorker.js` 的单仓库项目）；2024 年 Qt 编译版仿冒视频会议软件 **MiroTalk**（`MiroTalk.dmg`、`MiroTalk.msi`）与 **FreeConference**
  * **恶意家族**：**BeaverTail**（早期为嵌套于 NPM 包的混淆 JavaScript 窃密与加载器，2024 年 7 月起升级为 Qt 跨平台编译版本）与 **InvisibleFerret**（Python 跨平台模块化远控后门，含初始脚本 `.npl`、指纹模块 `.n2/pay`、远控窃密模块 `.n2/bow` 及按需拉取的 **AnyDesk** 扩展 `.n2/adc/any_<campaign_id>.py`）
  * **C2 与网络指标**：域名 `blocktestingto[.]com`；核心 C2 地址 `95.164.17[.]24:1224`、`185.235.241[.]208`、`144.172.74[.]48`、`144.172.79[.]23`、`167.88.168[.]152`、`167.88.168[.]24`、`172.86.123[.]35`、`45.61.129[.]255`、`45.61.130[.]0`、`45.61.160[.]14`、`45.61.169[.]187`
  * **代表性 SHA-256**：macOS DMG `000b4a77b1905cabdb59d2b576f6da1b2ef55a0258004e4a9e290e9f41fb6923`、`9abf6b93eafb797a3556bea1fe8a3b7311d2864d5a9a3687fce84bc1ec4a428c`；macOS Mach-O `0f5f0a3ac843df675168f82021c24180ea22f764f87f82f9f77fe8f0ba0b7132`；Windows MSI `36cac29ff3c503c2123514ea903836d5ad81067508a8e16f7947e3e675a08670`、`de6f9e9e2ce58a604fe22a9d42144191cfc90b4e0048dffcc69d696826ff7170`；BeaverTail JS `09a508e99b905330a3ebb7682c0dd5712e8eaa01a154b45a861ca12b6af29f86`；InvisibleFerret `35434e903bc3be183fa07b9e99d49c0b0b3d8cf6cbd383518e9a9d753d25b672`、`07183a60ebcb02546c53e82d92da3ddcf447d7a1438496c4437ec06b4d9eb287`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高薪技术招聘建联与在线面试邀约

* **行为序列与强迫交互**：
  1. **求职与社交平台精准触达**：攻击者在招聘平台投放信息模糊或匿名的开发岗位广告，或在 LinkedIn、X、电子邮件及开发者社区聊天频道冒充雇主、招聘机构或 AI/加密货币/NFT 企业招聘官，主动联系软件工程师与 Web3 开发者。
  2. **已知公开诱骗案例（2024 年 6–8 月）**：Unit 42 结合 Medium、LinkedIn 与 Reddit `r/webdev` 披露，假招聘账号 **`Onder Kayabasi`** 在 LinkedIn 与 X 冒充金融服务及区块链/智能合约招聘官接触目标，并安排在线视频或协作技术面试；其中一名开发者特意在虚拟环境中运行代码，观测到其外连 C2 地址 `95.164.17[.]24:1224`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Unit 42 2023/2024 报告）】**
> * 攻击者在求职平台、LinkedIn 与 X 上以雇主或区块链/Web3 行业招聘官身份主动接洽软件开发人员，借在线技术面试或工作邀约之名与目标建立信任并推进至本地代码评测环节。

![阶段 1 实景（报告原图）：Unit 42 梳理的 Contagious Interview 虚假招聘与恶意 NPM 包投递链路](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--5628f830f8_e05c0d8f.png)

#### 阶段 2：诱导克隆恶意 GitHub 仓库或安装仿冒视频会议软件

* **行为序列与强迫交互**：
  1. **恶意 NPM 仓库评审路径（2023 年主形态）**：在技术面试中，攻击者要求应聘者准备本地开发环境（通常为配置了 Git 与 Node.js/NPM 扩展的 Visual Studio Code），并向其发送托管于免费 GitHub 账号的仓库链接（此类账号通常仅建有单一且无后续更新的仓库，如 `brainjobs35/react-ecommerce` 或包含混淆脚本 `config/ServiceWorker.js` 的项目），以「代码评审/功能测试」为由诱导本地安装运行。
  2. **仿冒视频会议软件路径（2024 年 7 月起新形态）**：引导候选人下载安装伪装成 **MiroTalk**（macOS 下为需挂载运行的 `MiroTalk.dmg`，Windows 下为 `MiroTalk.msi`）或 **FreeConference** 的恶意程序用于线上通话。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Unit 42 2023/2024 报告）】**
> * 面试官要求候选人在本地开发环境下载并安装指定 GitHub 仓库中的 NPM 软件包以供代码审阅或分析；在 2024 年演进波次中，则引导应聘者下载安装伪装为 MiroTalk 或 FreeConference 的指定会议程序参与面试。

![阶段 2 实景（报告原图）：受害开发者在 GitHub Issues 披露以求职邀请名义诱导运行含混淆 ServiceWorker.js 的恶意仓库](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--5628f830f8_8916ca70.png)

#### 阶段 3：本地执行触发 BeaverTail 窃密与便携 Python 投递

* **行为序列与强迫交互**：
  1. **规避静态检测的人工触发执行**：由于恶意代码位于合法研发工具链的 NPM 包内且依赖用户手动在 Node.js 环境运行（或由受害者主动点击安装打开 `MiroTalk` / `FreeConference` 伪装登录窗体），传统安全网关与查毒引擎极难在静态阶段拦截。
  2. **初阶段信息窃取与二阶段拉取**：**BeaverTail** 在后台静默收集主机指纹、浏览器保存的登录凭据/信用卡信息（Windows 下按需从 C2 拉取辅助解密模块 `store.node`）以及桌面/浏览器扩展加密钱包数据（由 2023 年 9 款钱包扩增至 2024 年 Qt 版的 13 款，并新增 macOS 浏览器密码窃取及 Solana `~/.config/solana/id.json` 采集），将数据回传至 C2 的 `:1224/keys` 与 `:1224/uploads` 端点后，再从 `:1224/pdown` 与 `:1224/client/<campaign_id>` 拉取便携版 Python 运行环境（`%HOMEPATH%\.pyp\`）及 **InvisibleFerret** 初始引导脚本（`~/.npl`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（2024 年 Qt 版启动后仅呈现高仿 MiroTalk 或 FreeConference 空白登录界面作为掩护，恶意逻辑全在后台静默运行）。

#### 阶段 4：InvisibleFerret 持久化远控、全盘凭据收割与横向风险

* **行为序列与强迫交互**：
  1. **模块化载荷解密部署**：初始脚本 `.npl` 通过 `pip` 补齐 `pyWinhook`、`pyperclip`、`psutil`、`pywin32` 等依赖后，依次拉取主机指纹组件 `.n2/pay` 与远控窃密主模块 `.n2/bow`（2023 年早期版本在 macOS 上跳过 `.n2/bow`）。
  2. **TCP JSON 远控与多维度窃密**：**InvisibleFerret** 持续向 C2 发起 JSON 心跳通信并响应 8 类指令，涵盖任意命令执行、全局键盘/鼠标与剪贴板缓冲回传、强制终止 Chrome/Brave 进程以脱机解密浏览器凭据、递归检索并上传敏感情报文档与钱包文件至攻击者 FTP 服务器（2024 年新版特别强化全盘 `.env` 环境配置文件扫描），以及在需要深入交互控制时按需落地并拉起 **AnyDesk** 客户端。若受害者误用公司配发终端参与外部面试，则进一步演变为企业内网横向渗透跳板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **开发环境与运行时对抗**：早期 **BeaverTail** 将高度混淆的 JavaScript 藏入新建或篡改后的开源 NPM 项目，利用多数安全沙箱不支持在 Node.js 运行时直接执行 NPM 包以及研发团队日常允许克隆运行代码的特性降低查杀率；2024 年改用 **Qt 框架**以同一套源码同步交叉编译生成 Windows（`.msi`/`.exe`）与 macOS（`.dmg`/Mach-O）原生安装包，并依托真实会议应用名称与登录 GUI 消除安装疑虑。
* **InvisibleFerret 解码与通信机制**：全系 Python 脚本采用统一的 8 字符密钥前缀配合 Base64 与逐字节 XOR 循环解码；C2 会话采用自定义 TCP JSON 协议（`code` / `args` 字段）及独立 FTP 数据外传通道，并在 2024 年迭代中改用系统原生查找命令（Windows `findstr` / macOS `find`）提升按特征检索敏感文件的效率。
* **原则性防御缓解**：严禁在存有工作凭据或代码资产的企业配发终端上进行个人求职面试或运行第三方评估项目；审慎核验仅存在单一仓库且缺乏提交活跃度的 GitHub 账号与非官方渠道会议客户端；确需运行外部面试工程时应严格置于无个人钱包与生产密钥的隔离虚拟机或容器中，并在终端侧重点监控 `Node.js` 或 Qt 安装进程在用户主目录释放便携 Python 环境（`.pyp` / `.npl`）及异常连接非常用端口（如 `:1224`）的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: North Korea Campaigns Targeting Job Hunters](https://unit42.paloaltonetworks.com/two-campaigns-by-north-korea-bad-actors-target-job-hunters)
  * [Unit 42: North Korean Threat Actors Lure Tech Job Seekers](https://unit42.paloaltonetworks.com/north-korean-threat-actors-lure-tech-job-seekers-as-fake-recruiters)
