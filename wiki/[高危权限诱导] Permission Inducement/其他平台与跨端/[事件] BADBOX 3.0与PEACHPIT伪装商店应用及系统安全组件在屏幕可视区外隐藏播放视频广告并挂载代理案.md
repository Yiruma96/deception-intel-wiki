# [事件] BADBOX 3.0与PEACHPIT伪装商店应用及系统安全组件在屏幕可视区外隐藏播放视频广告并挂载代理案

* **攻击类型**：供应链预装后门 + 官方商店欺诈应用 · 屏幕可视区外透明播放器视频广告欺诈（Hidden Ad Fraud / SSAI 伪造）+ 静默住宅代理节点劫持（Proxyjacking）
* **活跃时间与地区**：2023 年底（初代 BADBOX 与 PEACHPIT 曝光，首建代码仓库于 2023 年 11 月末） → 2025 年（BADBOX 2.0 曝光） → 2026 年 1 月（新仓库启用切换）至 2026 年中期/11 月（BADBOX 3.0 曝光与阻断） · 覆盖**全球 200 余个国家与地区**（BADBOX 2.0 曾波及 222 个国家/地区超 **1,000 万台**设备；初代 BADBOX 观察到超 **74,000 台**设备；并行阻断的 XCPE 行动涉及 200+ 国家/地区超 **100 万台**设备） · BADBOX 3.0 峰值日均产生约 **400 亿次**广告竞价请求（超过 VASTFLUX 历史峰值 3 倍，占 HUMAN 防御平台全网 CTV 流量的 **4% 以上**）；单个模块仓库的第三备份 CDN 镜像在一个月内响应 **367,023 次**下载请求（约 482.7 GB，单次均值约 1.31 MB）；PXYEDGE 对外宣称约 **200,000** 可用节点，研究者监测所有代理服务峰值独立连接达 **340,000**、服务器集群至少 **43 组**；受虐待某应用标识流量中约 40% 总体请求与 80% 美国请求源自住宅代理出口 IP
* **涉事软件与样本**：
  * **恶意家族与模块**：**BADBOX / BADBOX 2.0（BB2DOOR）/ BADBOX 3.0**、**PEACHPIT**（涉及 Android 与 iOS 移动设备及 CTV 盒）、**vo1d** 模块、**MoYu** 广告欺诈模块（`admoyu_dex.jar`）、**myic** 代理模块（v66，2026 年 3 月首见）
  * **伪装应用与系统组件**：`com.shzhtxcz.txbox`（关联中国电子制造厂商 **TXCZ** 的出厂预装系统级 CTV 启动器）、`com.android.systemsafe`（伪系统安全组件，调用 `com.speed.adv` 加载 3 个 VAST 视频广告 SDK）、伪装为 `"GoogleAd"` 的系统应用（含 `com.speed.adv` 与 `com.google.AdActivity`）、仿冒谷歌包名的 `com.google.system.*` 模块类、官方应用商店中的 PEACHPIT 欺诈应用，以及测试构建中的 `"Chihi"` 特征串
  * **挂载的 11 个住宅代理网络**：10 个商业代理服务（Pawns、Earn、Packet、GaGa Node、HoneyGain、Repocket、Bright、Cashraven、MystNodes、Infatica，其中带标记的 Earn/Packet/GaGa Node/HoneyGain 在 XCPE 行动中被打击）及攻击者自营网络 **PXYEDGE**（`pxyedge[.]com`，于 2026 年 3 月 15 日注册，系 BADBOX 2.0 曝光的 **IpMoYu** 换壳延续）
  * **C2 与载荷托管基础设施**：`api.drgdj[.]top`、`file.drgdj[.]top`、`gh.drgdj[.]top`（基于 Cloudflare Workers 的自建 GitHub 代理）、`drgdj[.]top`、`api.pixelpioneerss[.]com`、`bur.thedynamicleap[.]com`、`47.113.90[.]237:8081`
  * **广告欺诈基础设施**：`adv.speed25[.]top:6789`、`39.108.226[.]196:8801`、`47.106.197[.]183:8802`、`ad3g[.]com`、`moyu88[.]xyz`、`ziyemy[.]shop`、`terrtest.oss-cn-hangzhou.aliyuncs[.]com`、`api.shzhtxcz[.]com`
  * **PXYEDGE / myic 基础设施**：`pxyedge[.]com`、`129.227.67[.]234`、`128.14.141[.]107`、`128.14.201[.]106`、`128.14.207[.]34`、`128.14.207[.]18`、`107.151.239[.]17`、`107.151.248[.]132`、`128.14.209[.]54`、`128.14.210[.]58`、`128.14.211[.]172`、`165.154.199[.]119`、`165.154.202[.]29`、`165.154.239[.]242`、`165.154.254[.]58`、`199.190.45[.]202`、`23.251.108[.]30`、`80.209.241[.]40`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：供应链固件预装与官方商店双轨投递

* **行为序列与强迫交互**：
  1. 在消费级硬件供应链侧，面向全球销售的低价未通过 Google Play Protect 认证的 AOSP 手机、平板及电视机顶盒在出厂前或分销链路中被预植后门（如与制造厂商 TXCZ 关联的系统级 CTV 启动器 `com.shzhtxcz.txbox` 及含硬编码控制端点的系统后门应用）；在已感染 BADBOX 的 Android 设备上会自动安装 PEACHPIT 组件。
  2. 与此同时，德国 BSI 公告指出，攻击者亦在官方应用商店上架携带 **PEACHPIT** 的欺诈应用，诱导 Android 与 iOS 手机、平板用户自行下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：静默回连模块目录与多冗余通道载荷拉取

* **行为序列与强迫交互**：
  1. 受感染设备开机联网后自动联系 C2（如 `api.drgdj[.]top`，通信路径含 `/dd/cc2`，历史模块曾直连 `47.113.90[.]237:8081/dd/cc`），获取结构化模块清单（指定模块名称、内部编号、版本计数——2026 年初已演进至 500 余版、待调用类与方法名、参数及多路下载源）。
  2. 部分模块在执行前先核验特定设备构建属性（`ro.txcz.model` 与 `persist.sys.txcz.adopen1`），随后按优先级从公共代码仓库、第二代码托管平台、自建文件服务器（`file.drgdj[.]top`）、开源 CDN 镜像或自建 Cloudflare Workers GitHub 代理（`gh.drgdj[.]top`）下载安装欺诈插件与代理模块，规避单点域名封堵与网络阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：屏幕可视区外透明播放器隐匿播放视频广告

* **行为序列与强迫交互**：
  1. 广告欺诈模块伪装为系统安全组件（`com.android.systemsafe`）或虚假应用 `"GoogleAd"`，通过 `com.speed.adv` 广告包加载合法的 VAST 视频广告 SDK，并向 TXCZ 域接口（`api.shzhtxcz[.]com/videoadmin/api/advertisement/getByModel`）或同源后端请求广告配置。
  2. 当触发隐藏播放分支（如 `showHideWindowAd`）时，应用启动后台服务并在屏幕可视区域边界之外渲染透明视频播放器，静默加载并播放 CTV 视频广告；机主屏幕表面维持完全正常状态，毫无视觉异常感知。
  3. 恶意模块同步借用主流合法 CTV 流媒体应用的包名身份发起广告请求（配合硬编码归因参数及部分无端设备参与的 SSAI 服务端广告插入伪造），使下游广告供应链误判为高价值家庭大屏展示，峰值日均产生约 **400 亿次**欺诈竞价请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默挂载 11 个住宅代理网络与流量洗白闭环

* **行为序列与强迫交互**：
  1. 同源模块清单同步向设备下发代理劫持载荷（含演进至 v66 的 `myic` 模块），在设备所有权人完全不知情且未授权的情况下，将终端接入 10 个商业住宅代理平台及攻击者自营的 **PXYEDGE**（IpMoYu 继任网络）。
  2. 受害者自费购买的家庭宽带被转化为商业代理出口节点供第三方购买转售（常用于撞库接管、批量注册与盗刷洗白），而 BADBOX 3.0 自身生成的虚假视频广告流量亦大量经由这些住宅代理 IP 出口发出（例如某被冒用应用约 40% 的总请求与 80% 的美国请求均来自住宅代理出口），使两条黑产链路互为掩护。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **系统组件伪装与双路径隐藏广告机制**：
  * `com.android.systemsafe`：内置 `com.speed.adv` 广告包并加载 3 个独立 VAST 视频广告 SDK，在可视区外透明窗口播放 CTV 视频广告。
  * 伪 `"GoogleAd"` 系统应用：同样基于 `com.speed.adv`，暴露活动 `com.google.AdActivity`，包含两条分支路径：`showAd`（渲染可见、有声视频广告用于表层伪装/调试）与 `showHideWindowAd`（启动后台服务并通过隐藏视图静默渲染广告）。
* **反分析解混淆与硬件指纹绑定**：
  * 部分模块运行前校验 `ro.txcz.model` 与 `persist.sys.txcz.adopen1` 系统构建属性，并将目标启动器包名分两阶段轻度混淆后动态还原为 `com.shzhtxcz.txbox`；广告配置接口 `api.shzhtxcz[.]com/videoadmin/api/advertisement/getByModel` 在沙箱测试环境下因设备指纹校验或服务端定向策略未返回下发配置，以此对抗安全分析环境。
* **包名仿冒与历史代码沿袭**：
  * 模块清单中的 Java 类采用 `com.google.system.*` 命名格式以混入正常 Android 系统进程列表；`admoyu_dex.jar` 引用 `com.ast.sdk`、`com.m.s.a.admy`、`com.mo.gd.inter.SDKMain` 等 MoYu 家族类；部分测试构建样本保留 `"Chihi"` 特征字符串。
* **持久化多备份分发架构**：
  * C2 响应 JSON/清单记录中为每个模块同时写入主下载源与跨平台多备份下载链接（涵盖公共代码仓、OSS 云存储 `terrtest.oss-cn-hangzhou.aliyuncs[.]com`、开源 CDN 镜像及 `gh.drgdj[.]top` Cloudflare Workers GitHub 代理），确保单一仓库下架后载荷仍可持续分发。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Satori Threat Intelligence Disruption: BADBOX 3.0 and PEACHPIT Ad Fraud Operation](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-3-0-hides-the-largest-ad-fraud-operation-ever-disclosed-inside-infected-tv-boxes)
  * [PEACHPIT Mobile Ad-Fraud Botnet Technical Advisory](https://www.bsi.bund.de/EN/Themen/Verbraucherinnen-und-Verbraucher/Cyber-Sicherheitslage/Methoden-der-Cyber-Kriminalitaet/Botnetze/Steckbriefe-aktueller-Botnetze/Steckbriefe/PEACHPIT/peachpit_node.html)
* [HUMAN Security Disrupts BADBOX 3.0 Ad Fraud Operation - HUMAN Security](https://www.humansecurity.com/newsroom/human-disrupts-badbox-3-0-ad-fraud-operation)
* [BADBOX 3.0 Botnet: 40 Billion Daily Ad Fraud Requests Explained - Aviatrix](https://aviatrix.ai/threat-research-center/badbox-30-botnet-returns-with-record-breaking-40-billion-daily-ad-requests)
