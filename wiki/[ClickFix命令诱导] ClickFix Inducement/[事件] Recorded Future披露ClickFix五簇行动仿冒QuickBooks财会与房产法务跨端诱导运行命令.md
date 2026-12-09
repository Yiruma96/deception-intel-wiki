# [事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令

* **攻击类型**：ClickFix 命令诱导（跨 Windows/macOS 操作系统自适应诱导、垂直行业 SaaS 仿冒与离线 PDF/Google Docs 跳板）
* **活跃时间与地区**：2024-05 至 2026-03（Recorded Future 披露 5 大并行集群，另关联 2026-02-28 哥伦比亚 B2B 实样与 2026-04-07 拉美政务实样）· 欧美财会（美国报税季 `1 月–4 月 15 日`）、美国房地产（`Zillow`）、法律服务、AI 营销及全球酒旅与拉美政企行业 · 集群 3 单簇即启用超 `40` 个带 `"bird"` 关键词仿冒域，集群 1 关联 `29` 个高龄/劫持域，集群 2 关联 `15+` 客服域，集群 4 与 5 分别追踪 `20` 个与 `6` 个主力诱饵域
* **涉事软件与样本**：
  * **仿冒品牌与机构**：`Intuit QuickBooks`、`Zillow`、`Booking.com`、`Birdeye`、苹果 `macOS` 系统存储优化/辅助工具、拉美警方司法文书（巴西圣保罗/阿拉戈斯州民事警察局 `DRCI/DEIC`）与 `Google Docs`（哥伦比亚供应商 `Servifetec SAS` 致 `Drummondltd`）
  * **投递恶意家族**：`NetSupport RAT`（`neservice.exe`）、`MacSync`（macOS 窃密器）、`Lumma Stealer`、`RedLine Stealer`、以及本地关联家族 `LatAm-Gov-PDF-ClickFix` 与 `ClickFix-GoogleDocs-Workers`
  * **代表性钓鱼域、下载器与 C2（已去活）**：
    * 集群 1（QuickBooks）：`fomomforhealth[.]com`、`mrinmay[.]net`、`visitbundala[.]com`、`elive777a[.]com`（投放 `nobovcs[.]com/bibi.php` -> `at.7z`/`lnk.7z`/`7z.exe` -> C2 `gologpoint[.]com` / `62[.]164[.]177[.]230`）
    * 集群 2（Booking.com）：`sign-in-op-token[.]com`、`thestayreserve[.]com`、`hotelupdatesys[.]com`、`accountpulse[.]help`（投放 `bkng-updt[.]com` / `checkpulses[.]com` -> C2 `chrm-srv[.]com`、`ms-scedg[.]com` / `152[.]89[.]244[.]70`）
    * 集群 3（Birdeye）：`acebirdrep[.]com`、`fixbirdrank[.]com` 等 `40+` 域（拉取 `alababababa[.]cloud/cVGvQio6[.]txt`）
    * 集群 4 & 5（macOS / 双端）：`macosapp-apple[.]com`、`valetfortesla[.]com`、`cryptonews-info[.]com`（IP `45[.]144[.]233[.]192`）；`mac-os-helper[.]com`、`macos-storageperf[.]com`、`apple[.]diagnostic[.]wiki`（C2 `octopox[.]com`、`joeyapple[.]com`）
    * 本地实样端点：`104[.]249[.]10[.]197/index[.]php`（关联 `oficiospolicia[.]com`）、`google-securedocs[.]makeneg458[.]workers[.]dev/s?id=l69l06y0`
  * **代表性 SHA-256 哈希**：
    * 集群 1/2：`at.7z` `c0af6e9d848ada3839811bf33eeb982e6c207e4c40010418e0185283cd5cff50` / `397dcea810f733494dbe307c91286d08f87f64aebbee787706fe6561ed3e20f8`、`lnk.7z` `5d821db386c7c879caeabf3e9f94c94a48eec6ec5a3a0efbae9d69da3f52c1db`、`7z.exe` `43907e54cf3d1258f695d1112759b5457576481072cc76a679b8477cfeb3db87`、`7z.dll` `b17c3e4058aacdcc36b18858d128d6b3058e0ea607a4dc59eb95b18b7c6acc7c`
    * 本地实样 `LatAm-Gov-PDF-ClickFix`：`8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c`（`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/LatAm-Gov-PDF-ClickFix_8aae82dfe337_8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/LatAm-Gov-PDF-ClickFix_8aae82dfe337761e.pdf`）
    * 本地实样 `ClickFix-GoogleDocs-Workers`：`5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3`（`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-GoogleDocs-Workers_5228446007c9_5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-GoogleDocs-Workers_5228446007c92989.htm`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高龄域名与行业定制诱饵精准渗透财会、酒旅、法务及政务受众

* **行为序列与强迫交互**：
  1. **五簇垂直品牌仿冒（Recorded Future 2024-05–2026-03）**：攻击者利用高龄域名与被黑网站，分别围绕美国报税季 `Intuit QuickBooks`（后期转投房产 `Zillow`）、`Booking.com` 酒店订单/后台校验、`Birdeye` 营销门户及 `macOS` 系统清理场景构建高仿落地页；Recorded Future 基于 HTML 内容分析中的 DOM 哈希、页面标题与静态图片特征聚出 5 个独立运作集群。
  2. **跨载体 PDF 与 B2B 供应链文档实样**：在 `8aae82df` 巴西政企定投中，攻击者投递仿冒圣保罗与阿拉戈斯州民事警察局的传唤公函 PDF（点名 `REAL P.B SOLUCOES E TECNOLOGIA LTDA`），借“司法保密”诱导点击 `/URI` 跳往裸 IP ClickFix 页；在 `52284460` 中，攻击者仿造 `Google Docs` 渲染模糊的哥伦比亚供应商 `Servifetec SAS` 认证资料页并弹窗拦截。
* **真实诱骗原话 / 界面文案**：

> **【集群 1/4/5 业务与系统清理诱饵文案】**
> * `"Verify you are human by completing the action below."` / `"needs to review the security of your connection before proceeding."`（英语：QuickBooks 仿冒页假 Cloudflare 验证与连接安全审查提示）
> * `"finds and removes temporary system files"`（英语：macOS 终端清理诱饵功能说明）
>
> **【本地 PDF 公函与假 Google Docs 实样文案（8aae82df / 52284460）】**
> * `"OFÍCIO REQUISITÓRIO Nº 1044/2026 — DRCI/DEIC/PCSP-PCAL"` / `"Conteúdo sob sigilo judicial (Art. 201, § 6º, CPP)."` / `"ACESSAR CONTEÚDO DO OFÍCIO"`（葡萄牙语：“第 1044/2026 号征询公函” / “内容受司法保密令约束” / “访问公函完整内容”）
> * `"Security verification required / To access this document, please install your organization's security certificate"`（英语：“需要安全验证 / 要访问此文档，请安装贵组织的安全证书”）

#### 阶段 2：前端操作系统探测与多样式假验证交互劫持剪贴板

* **行为序列与强迫交互**：
  1. 集群 4 在前端检测访客操作系统（Windows 与 macOS），动态下发对应平台的视觉引导模板与独立编码命令；集群 2 要求访客先完成含 `"bucket"`（水桶）图片的固定九宫格假 reCAPTCHA v2 验证，再跳转至粘贴指引页。
  2. 点击验证或 `"Copy to clipboard"` 按钮时，Windows 模板大多静默写入高度混淆的命令行（`52284460` 同步向 `/api/stats/copy-event` 上报转化遥测）；双端/macOS 变体则常引导受害者手工复制页面给出的编码指令。
* **真实诱骗原话 / 界面文案**：

> **【本地实样假证书弹窗诱导文案（52284460）】**
> * `"This is a standard security procedure for protected documents. The certificate only needs to be installed once."`（英语：“这是受保护文档的标准安全流程，证书仅需安装一次。”）
> * `"Security Certificate Installer / Official certificate from your organization / Encrypted installation command"`（英语：“安全证书安装器 / 来自贵组织的官方证书 / 加密安装命令”）
> * `"Copy to clipboard"` / `"Copied!"`（英语：“复制到剪贴板” / “已复制！”）

![阶段 2 实景（报告原图）：Recorded Future 绘制的 ClickFix 跨 Windows/macOS 五大威胁集群总览图](../assets/report_screenshots/p4_cf/www-recordedfuture-com-bcd707b2d5_aee5fab7.png)

#### 阶段 3：Windows `Win+R` 与 macOS Terminal 分步指引强迫执行无文件阶段器

* **行为序列与强迫交互**：
  1. Windows 访客在仿冒 QuickBooks 或 `Google Docs` 弹窗（`52284460` 内嵌 6 步循环桌面动画教程与 10 秒解锁倒计时）指引下，按下 `Win + R`、`Ctrl + V` 并回车；剪贴板指令以极简窗口参数与自引用字符串拼接重组执行原语，绕过浏览器下载隔离直连远端拉取阶段器。
  2. macOS 访客（集群 4 与 5）被引导打开自带 Terminal 粘贴并运行经 Hex 转 Base64 或直接 Base64 封装的指令，以静默无证书校验参数向托管域请求脚本并直接管道送入 `zsh` 内存执行。
* **真实诱骗原话 / 界面文案**：

> **【QuickBooks 仿冒页 `Win+R` 三步指引（Cluster 1 截图实录）】**
> * `"To better prove you are not a robot, please: 1. Press & hold the Windows Key + R. 2. In the verification window, press Ctrl + V. 3. Press Enter on your keyboard to finish."`（英语：“为更好证明您不是机器人，请：1. 按住 Windows 键 + R。2. 在验证窗口按 Ctrl + V。3. 按键盘 Enter 键完成。”）
> * `"You will observe and agree: \"I am not a robot - reCAPTCHA Verification ID: 407634\""`（英语：“您将看到并同意：‘我不是机器人 - reCAPTCHA 验证 ID：407634’”）
>
> **【假 Google Docs 等待解锁动画提示（52284460）】**
> * `"Waiting for verification... Please wait ~10 seconds after running the command"` / `"Certificate installed successfully!"` / `"Unlocked!"`（英语：“等待验证……运行命令后请等待约 10 秒” / “证书安装成功！” / “已解锁！”）

![阶段 3 实景（报告原图）：仿冒 Intuit QuickBooks 业务页的假 Cloudflare Win+R 三步验证弹窗（fomomforhealth[.]com）](../assets/report_screenshots/p4_cf/www-recordedfuture-com-bcd707b2d5_0ccbdba0.png)

#### 阶段 4：双端落地窃密/远控载荷并实施桌面伪装消除怀疑

* **行为序列与强迫交互**：
  1. 在集群 1 与 2 中，`bibi.php` / `script.ps1` 借词汇表随机组合浪漫风格目录名（如 `%LOCALAPPDATA%` 下的 `"Heart"` / `"Soul"` / `"Desire"` 或 `"DesireSpark Serenade"`），下载 `7z.exe` 与加密包 `at.7z`（密码 `"pppp"`）及 `lnk.7z`，解压释放 `NetSupport RAT`（`neservice.exe`）并劫持或写入 `Startup` 启动目录快捷方式持久化，随后回连 C2。
  2. 在集群 3 中，载荷下载后浏览器自动重定向至官方 `birdeye.com` 掩盖异常；在集群 4 与 5 中，macOS 终端指令以 `nohup` 与后台符延续进程并落地 `MacSync` 窃密器；在 `52284460` 中，远端回传解锁标志后网页移除模糊遮罩以完成欺骗闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **标准四段式离地执行范式**：
  * 五簇行动在跨系统实现上高度收敛为“高度编码或碎片化输入 → 原生可信系统壳（`powershell.exe`、`zsh`、`bash`）启动 → 远端恶意基础设施接入 → 内存管道直接执行”，最大程度减少早期磁盘取证痕迹。
* **指令混淆、反分析注释与无宏跳板构造**：
  * Windows 载荷普遍混用大小写随机化与参数缩写（如 `-wINDoW MiNI`、`-w h`），并借助字符串截取或替换动态拼接执行语句以躲避明文字串匹配；集群 3 脚本保留的西里尔语注释明确记录其构造用于绕过 Cloudflare 静态分析。
  * 关联本地实样呈现两类前沿演化：`8aae82df` PDF 零宏零脚本，仅靠 `/Action /URI` 注释指向公网裸 IP 规避邮件网关检测；`52284460` 依托 Cloudflare `workers.dev` 边缘域托管，并集成指纹信标、转化上报与短周期轮询解锁状态机。
* **防御缓解要点**：聚焦初始访问、用户执行与持久化三大战术环节，建议在企业策略层面限制非运维岗位调用 Windows `Win+R` 运行框，开启 PowerShell 约束语言模式及应用程序控制，并在 macOS 经 MDM 管控异常 Shell 解析行为，同时阻断浏览器向剪贴板投毒后跨端拉起无盘脚本执行链路。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Recorded Future Insikt Group: ClickFix Campaigns Targeting Windows and macOS](https://www.recordedfuture.com/research/clickfix-campaigns-targeting-windows-and-macos)
* **真实下载样本**：
  * MalwareBazaar 在野样本 `LatAm-Gov-PDF-ClickFix`（SHA-256：`8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c`）：[bazaar.abuse.ch/sample/8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c/](https://bazaar.abuse.ch/sample/8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c/)
  * 本地样本总库路径（PDF 诱饵）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/LatAm-Gov-PDF-ClickFix_8aae82dfe337_8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/LatAm-Gov-PDF-ClickFix_8aae82dfe337761e.pdf`
  * 本地样本总库路径（Google Docs Workers，SHA-256：`5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3`）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-GoogleDocs-Workers_5228446007c9_5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-GoogleDocs-Workers_5228446007c92989.htm`
  * 关联本地样本剖析档案：`[sample] ClickFix_202604_LatAmPoliceGov_PDF_URI_10424910197_8aae82df.md`、`[sample] ClickFix_GoogleDocs_2026Feb_CloudflareWorkersTelemetry_52284460.md`
