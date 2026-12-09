# [事件] Latrodectus接班IcedID假版权投诉与WebDAV_MSI及ClickFix加载器

* **攻击类型**：ClickFix 命令诱导 / 假版权侵权投诉与 WebDAV 远程 MSI 投递
* **活跃时间与地区**：2023-07/08（C2 与开发基础设施搭建）至 2024-05（Proofpoint 与 Elastic 披露波次），关联 2026-12-06 本地 MSI 在野实样 · 欧美及全球企业办公终端 · Proofpoint 观测 2024 年 2 月起开展近十余起行动（`TA577` 于 2023 年 11 月实施至少 3 起，`TA578` 自 2023-12 与 2024-01 中旬起为主力分发者）；假 DMCA 投诉威胁索赔最高 `140,000` 美元；Team Cymru 统计 C2 设站频次由 2023 年底每 `2.32` 天 1 个（均寿 15 天）加速至 2024 年初每 `1.18` 天 1 个（均寿 9 天）
* **涉事软件与样本**：
  * **恶意家族与归因**：`Latrodectus`（被评估为 `IcedID` 开发者打造的新型加载器与潜在继任者，共享后端跳转主机；关联初始访问代理 `TA577`、`TA578`，曾通过 `DanaBot` 投递）
  * **伪装载体与组件**：伪冒 Bitdefender 内核驱动 `TRUFOS.SYS` / `TRUFOS.DLL`；Google Firebase 托管 JS、压缩 JS/ISO-LNK、远程 WebDAV 共享包（`gsm.msi`、`escape.msi`、`cisa.msi`、`upd.msi`）；本地实样 `ClickFix-SkinFrame-MSI`（伪填 `Microsoft Corporation` / `Exchange ActiveSync Invoker`、`NotSigned`，内嵌 `msu.exe`）
  * **典型外联与 C2（已去活）**：诱饵与载荷端点 `hxxps://clockwise[.]com[.]sa/oqa/?8406`、`hxxps://jiwypiy9[.]org/...`、`hxxps://hukosafaris[.]com/...`、`hxxp://superior-coin[.]com/...`、`hxxp://178[.]23[.]190[.]199:80/share/gsm[.]msi`、`hxxp://5[.]252[.]21[.]207/share/escape[.]msi`、`hxxp://95[.]164[.]3[.]171/share/cisa[.]msi`、`hxxp://sokingscrosshotel[.]com/share/upd[.]msi`；C2 域 `aytobusesre[.]com/live/`、`scifimond[.]com/live/`、`popfealt[.]one/live/`、`miistoria[.]com/live`、`plwskoret[.]top/live`、`drifajizo[.]fun/live/`、`titnovacrion[.]top/live/` 等（藏于 Cloudflare 后方）
  * **代表性 SHA-256 哈希**：
    * 主干样本（Proofpoint / Elastic）：DLL `e99f3517a36a9f7a55335699cfb4d84d08b042d47146119156f7f3bab580b4d7`、`97e093f2e0bf6dec8392618722dd6b4411088fe752bedece910d11fffe0288a2`、`d9471b038c44619739176381815bfa9a13b5ff77021007a4ede9b146ed2e04ec`、`5d881d14d2336273e531b1b3d6f2d907539fe8489cbe80533280c9c72efa2273`、`aee22a35cbdac3f16c3ed742c0b1bfe9739a13469cf43b36fb2c63565111028c`（`TRUFOS.DLL`）、`71fb25cc4c05ce9dd94614ed781d85a50dccf69042521abc6782d48df85e6de9`；MSI `781c63cf4981fa6aff002188307b278fac9785ca66f0b6dfcf68adbe7512e491`、`88573297f17589963706d9da6ced7893eacbdc7d6bc43780e4c509b88ccd2aef`、`ee1e5b80a1d3d47c7703ea2b6b64ee96283ab3628ee4fa1fef6d35d1d9051e9f`；LNK `db03a34684feab7475862080f59d4d99b32c74d3a152a53b257fd1a443e8ee77`；JS `bb525dc6b7a7ebefd040e01fd48d7d4e178f8d9e5dec9033078ced4e9aa4e241`、`f9c69e79e7799df31d6516df70148d7832b121d330beebe52cff6606f0724c62`
    * 关联本地 MSI 实样：`12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6`（本地归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-SkinFrame-MSI_12fe61296e87_12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-SkinFrame-MSI_12fe61296e87a804.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借企业联系表单与邮件发送定制化版权投诉及项目报价诱饵

* **行为序列与强迫交互**：
  1. **TA577 邮件波次（2023-11-24 与 2023-11-28）**：攻击者一改过往邮件劫持模式，以普通项目预算确认（如 `Re: Scan Duplication Concerns`）或回复线程发送含恶意 URL 的邮件，诱使收件人点击查看所谓项目估算文档。
  2. **TA578 联系表单版权威慑波次（2024-02-20 起）**：`TA578` 在多家目标企业官网联系表单中提交定制化法务投诉，URL 嵌入受害企业域名与被冒用公司名称，制造即将面临 DMCA 诉讼与高额法定赔偿的紧迫压力。
* **真实诱骗原话 / 界面文案**：

> **【TA577 项目估算确认邮件原话（2023-11-24）】**
> * `"Last week your manager asked me to calculate and form a finalized estimate for a next month project. Confirm it today please, I will be on vacation tomorrow: ... Please find link Docs"`（英语：“上周贵司经理让我为下月项目核算并形成最终估算表。请今天确认，我明天休假：……请查阅文档链接”）
>
> **【TA578 官网联系表单假 DMCA 版权侵权投诉原话（2024-02-20）】**
> * `"You are infringing on a copyright-protected images owned by our company..."`（英语：“贵方正在侵犯本公司持有的受版权保护图片……”）
> * `"Take a look at this document with the URLs to our images you utilized at ... and our previous publications to get the proof of our copyrights. Download it and see for yourself:"`（英语：“请查看这份文档，内含贵方在……使用的我司图片链接及过往出版物以核验我司版权证明。请自行下载查看：”）
> * `"I believe that you willfully infringed our rights under 17 U.S.C. Section 101 et seq. and can be liable for statutory damages of up to $140,000 as set forth in Section 504 (c) (2) of the Digital Millennium Copyright Act (DMCA) therein."`（英语：“本人认为贵方根据《美国法典》第 17 编第 101 条及后续条款故意侵权，依据《数字千年版权法》（DMCA）第 504(c)(2) 条可能承担最高 140,000 美元的法定损害赔偿责任。”）
> * `"In case you do not cease the use of the aforementioned infringing materials a law suit will likely be commenced against you."`（英语：“若贵方不停止使用上述侵权材料，我方极可能对贵方提起诉讼。”）

![阶段 1 实景（报告原图）：TA577 以项目估算确认名义投递外链文档的钓鱼邮件原图](../assets/report_screenshots/p4_cf/www-proofpoint-com-c79529555a_f53f5f81.png)

![阶段 1 实景（报告原图）：TA578 滥用企业官网联系表单提交假 DMCA 版权侵权索赔投诉的实景邮件](../assets/report_screenshots/p4_cf/www-proofpoint-com-c79529555a_ee137a71.png)

#### 阶段 2：定制落地页导流或 ClickFix 假验证引导下载脚本与 MSI 容器

* **行为序列与强迫交互**：
  1. 在 `TA578` 版权投诉链中，受害者点击邮件链接后跳转至同时显示受害企业域名与冒名维权方的定制落地页，页面自动下载或诱导点击按钮从 Google Firebase 获取臃肿 JavaScript 脚本；`TA577` 早期链则投递压缩 JS 或含 LNK 的 ISO 映像。
  2. 在后续演进的 ClickFix 实样（`12fe6129`）中，攻击者省去传统附件投递，改在假人机校验页面将 `msiexec` 静默参数写入剪贴板，引导用户在 `Win + R` 运行框触发远程 MSI 安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面对话文案（本地 `12fe6129` 实样为二阶段独立 MSI 容器）。

#### 阶段 3：滥用 WMI、WebDAV 与未签名 MSI 容器绕过拦截并持久化驻留

* **行为序列与强迫交互**：
  1. 大体积混淆 JS 通过 WMI 调起系统 `msiexec` 挂载并安装远程 WebDAV 共享的 `.msi`（如 `gsm.msi`、`cisa.msi`），解压释放加壳伪装为 Bitdefender 驱动 `TRUFOS.SYS` 的 `Latrodectus` DLL，并通过特定导出函数（`scab`、`nail` 或 `fin`）启动。
  2. 在 `12fe6129` MSI 实样中，安装包在元数据伪填 `Microsoft Corporation` 与 `Exchange ActiveSync Invoker`（实为未签名的 `Python MSI Library` 构建包），配置每用户安装路径并隐藏“添加或删除程序”条目，借助异步自定义动作 `LaunchPay` 在安装末段直接拉起 `msu.exe`。
  3. `Latrodectus` 校验运行环境通过后，将自身复制至 `%AppData%\Custom_update\` 目录并以音量序列号衍生文件名落地，结合自删除技术抹除原运行文件，再经 COM 接口注册登录自启计划任务 `Updater`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗对话文案。

#### 阶段 4：主机侦察与二阶段载荷调度

* **行为序列与强迫交互**：
  1. 驻留后的 `Latrodectus` 将采集的操作系统版本、硬件标识、用户名、桌面文件列表与进程父子血缘关系经加密通道回传 C2 完成注册，并轮询指令。
  2. 作为初始访问代理（IAB）通用跳板，该加载器支持按指令开展域环境与杀软侦察，或直接下载执行二阶段 PE、DLL、内存 Shellcode 及传统 `IcedID` 核心载荷（`bp.dat`），为后续勒索或窃密入侵打开通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反沙箱与运行时 API 隐藏架构**：
  * `Latrodectus` 先通过滚动算术异或（或早期 PRNG）解密配置与字符串，再利用 PEB 遍历结合 CRC32 校验和动态解析系统 DLL 导出表，隐蔽导入依赖。
  * 启动阶段串联校验调试器标记、系统版本关联的最小运行进程数阈值（Win10 及以上至少 `75` 个、早期版本至少 `50` 个）、`IsWow64Process` 架构匹配及有效 MAC 地址，并以拼写异常的互斥体 `runnung` 防止重复感染。
* **隐蔽通信与自我抹除对抗**：
  * 载荷利用基于 NTFS 备用数据流（`:wtfbbq`）的进程运行中自删除手法干扰取证，C2 通信采用 RC4（固定密钥 `12345`）加 Base64 封装，由 `CLEARURL`、`URLS`、`COMMAND` 与 `ERROR` 调度 11 个内置指令处理器（含桌面枚举、进程树采集、系统侦察与载荷拉起），并借助鼠标坐标与系统开机时长联合随机化信标间隔。
* **关联 MSI 实样特征与防御要点（`12fe6129`）**：
  * 实测 OLE2 数据库表明，该包伪造微软邮件组件名义却处于 `NotSigned` 状态，设置 `ARPSYSTEMCOMPONENT = 1` 与三项防卸载/修改标记掩藏软件列表，在 `InstallExecuteSequence` 末段经 `LaunchPay` 异步拉起 `[LocalAppDataFolder]\EasInv\msu.exe`。
  * **高阶防御缓解**：按初始访问、执行与防御规避三个宏观战术维度，在邮件/Web 网关阻断联系表单外链与大型混淆 JS 落地，在终端侧拦截脚本宿主经 WMI/运行框调用 `msiexec` 访问远端 WebDAV 共享、加载未签名伪冒厂商 MSI 及 `rundll32` 从 `AppData` 执行非常规导出函数的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint & Team Cymru: Latrodectus — This Spider Bytes Like Ice (2024-04-04)](https://www.proofpoint.com/us/blog/threat-insight/latrodectus-spider-bytes-ice)
  * [Elastic Security Labs: Spring Cleaning with LATRODECTUS — Replacement for IcedID (2024-05-15)](https://www.elastic.co/security-labs/threat-command/spring-cleaning-with-latrodectus)
* **真实下载样本**：
  * MalwareBazaar 在野样本（SHA-256：`12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6`）：[bazaar.abuse.ch/sample/12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6/](https://bazaar.abuse.ch/sample/12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6/)
  * 本地样本总库路径（原始归档）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-SkinFrame-MSI_12fe61296e87_12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.zip`
  * 本地样本总库路径（解包载荷）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-SkinFrame-MSI_12fe61296e87a804.msi`
  * 关联本地样本剖析档案：`[sample] ClickFix_202612_FakeCaptcha_SkinFrame_ExchangeActiveSync_WiX_MSI_12fe6129.md`
