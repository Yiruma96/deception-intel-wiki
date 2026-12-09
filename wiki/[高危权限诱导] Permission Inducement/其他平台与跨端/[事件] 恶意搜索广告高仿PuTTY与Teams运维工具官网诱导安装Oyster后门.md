# [事件] 恶意搜索广告高仿PuTTY与Teams运维工具官网诱导安装Oyster后门

* **攻击类型**：恶意广告与搜索引擎投毒（Malvertising / SEO Poisoning）· 仿冒运维及办公软件下载站诱导安装木马化程序（高危权限诱导 / 初始访问与持久化）
* **活跃时间与地区**：2023 年 9 月首次发现家族踪迹；2024 年 5–6 月 Rapid7 连续披露 3 起仿冒 Microsoft Teams 实战感染事件；2025 年 6–7 月 Arctic Wolf 监测到面向企业 IT 与运维人员的 PuTTY、WinSCP 仿冒广告波次。
* **涉事软件与样本**：伪装目标涵盖 PuTTY、WinSCP、Microsoft Teams 及 Google Chrome；代表性仿冒域名包括 `micrsoft-teams-download[.]com`、`updaterputty[.]com`、`putty[.]run` 等；代表性安装包为 `MSTeamsSetup_c_l_.exe`、`TMSSetup.exe`，分别滥用空壳商贸公司（`Shanxi Yanghua HOME Furnishings Ltd`、`Shanghai Ruikang Decoration Co., Ltd`）的有效 Authenticode 代码签名证书；恶意家族为 Oyster（又称 Broomstick / CleanUpLoader），载荷组件包括 `CleanUp30.dll`、`CleanUp.dll` 与 `twain_96.dll`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索引擎广告与 SEO 投毒引流

* **行为序列与强迫交互**：
  1. 企业员工或 IT 运维人员在 Google、Bing 等搜索引擎检索 Microsoft Teams、PuTTY 或 WinSCP 下载链接时，命中置顶的恶意赞助广告或 SEO 投毒条目。
  2. 广告条目利用拼写近似的品牌标识与“官方下载”话术掩盖跳转目的地，将用户引向攻击者控制的仿冒下载门户。
* **真实诱骗原话 / 界面文案**：

> **【Bing 恶意赞助搜索广告文案（PuTTY 诱饵）】**
> * `"Putty Official | Try Putty | Putty"`（PuTTY 官方 | 试用 PuTTY | PuTTY）
> * `"Sponsored · Learn more Putty. Putty Offificial comunity"`（赞助推广 · 了解更多 PuTTY。PuTTY 官方社区）
> * `"Download — Latest version / Previous versions"`（下载 — 最新版本 / 历史版本）
> * `"Official Website — Official Community / Working with Remote Connection"`（官方网站 — 官方社区 / 远程连接工具）

![阶段 1 实景（报告原图）：Bing 搜索结果中伪装为 PuTTY 官方社区与下载入口的恶意赞助广告](../../assets/report_screenshots/p1_perm/arcticwolf-com-e7ca237adc_1f45ef91.png)

#### 阶段 2：高仿官网下载页诱导获取木马化安装包

* **行为序列与强迫交互**：
  1. 受害者跳转至视觉风格与微软官网高度一致的拼写仿冒站点（如 `micrsoft-teams-download[.]com`），页面配备常规 Cookie 提示栏与桌面端下载按钮以降低警觉。
  2. 点击下载按钮后，页面经重定向链从攻击者托管域名下发伪装安装包（如 `MSTeamsSetup_c_l_.exe` 或 `TMSSetup.exe`）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Microsoft Teams 下载页界面文案】**
> * `"Switch to the new Microsoft Teams today to scale your business and achieve more together. Learn more >"`（立即切换至新版 Microsoft Teams，助力业务扩展与高效协作。了解更多 >）
> * `"The new Microsoft Teams is now generally available"`（新版 Microsoft Teams 现已全面推出）
> * `"Collaborate more effectively with a faster, simpler, smarter and more flexible Teams."`（借助更快、更简洁、更智能且更灵活的 Teams 更高效地协作。）
> * `"Download app for desktop"`（下载桌面端应用）

![阶段 2 实景（报告原图）：域名为 micrsoft-teams-download.com 的高仿 Microsoft Teams 桌面端下载页面](../../assets/report_screenshots/p1_perm/www-rapid7-com-888d576af7_1cc6dda4.png)

#### 阶段 3：双层真假包裹执行与代码签名信任滥用

* **行为序列与强迫交互**：
  1. 伪装安装包具备正规 CA 签发的有效商业代码签名证书（归属无关商贸或装饰企业）并沿用官方应用图标，绕过部分终端信任告警。
  2. 受害者双击运行安装程序后，装载器静默释放恶意 DLL 载荷并在后台拉起，同时在前台正常启动内嵌的合法官方安装程序（如真 Microsoft Teams 安装向导），以正常安装体验掩盖后台入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：伪装安装包 MSTeamsSetup_c_l_.exe 文件属性，显示携带 Microsoft Teams 图标及无关企业有效 EV 代码签名](../../assets/report_screenshots/p1_perm/www-rapid7-com-888d576af7_caf4e072.png)

#### 阶段 4：持久化驻留、主机指纹回传与后续侦察

* **行为序列与强迫交互**：
  1. 后台恶意 DLL 创建互斥锁防止重复实例运行，并分别通过系统计划任务（如 `ClearMngs` 或每 3 分钟触发的任务）与用户启动目录快捷方式（`DiskCleanUp.lnk`）建立持久化驻留。
  2. 后门采集宿主机计算机名、域归属、当前账户权限及系统版本等指纹信息，编码后通过 HTTP POST 回传至远程 C2 基础设施。
  3. 建立远程控制会话后，攻击者执行人机交互式内网与域环境枚举，并伺机投递后续多阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 3 实景（报告原图）：OysterLoader 二阶段内存 Shellcode 控制流概览，标注自定义解压、重定位修正、动态 API 解析与内存保护切换流程](../../assets/report_screenshots/p1_perm/www-sekoia-com-8c33a2e080_ce48756a.png)

### 真实样本静态逆向与代码对抗特征

* **资源段双载荷封装**：木马化安装包在其 PE 资源段中同时嵌入恶意后门 DLL 与官方合法安装器，运行期动态提取至系统临时目录，以并行启动合法程序实现社会工程掩护与防御规避。
* **自定义字符混淆与通信封装**：Oyster 后门采用“反转 + 256 字节硬编码映射表”的对称编解码机制保护配置字符串、C2 地址及回传的 JSON 主机指纹，底层基于开源 C++ 网络库 `Boost.Beast` 维护 HTTP/WebSocket 通信。
* **系统合法组件代理驻留**：持久化与执行阶段反复借用 Windows 系统自带进程调用 DLL 导出函数（如 `Test` 或 `DllRegisterServer`），并结合时间延迟机制规避自动化沙箱检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Arctic Wolf: Malvertising Campaign Delivers Oyster Backdoor](https://arcticwolf.com/resources/blog/malvertising-campaign-delivers-oyster-broomstick-backdoor-via-seo-poisoning-trojanized-tools)
  * [Rapid7: Malvertising Leads to Execution of Oyster Backdoor](https://www.rapid7.com/blog/post/2024/06/17/malvertising-campaign-leads-to-execution-of-oyster-backdoor)
* [OysterLoader Unmasked: The Multi-Stage Evasion Loader - Sekoia](https://www.sekoia.com/blog/oysterloader-unmasked-the-multi-stage-evasion-loader)
* [Zscaler ThreatLabz: Intelligence Insights - Fake PuTTY & WinSCP Ads](https://www.zscaler.com/jp/blogs/product-insights/intelligence-insights-july-2025)
